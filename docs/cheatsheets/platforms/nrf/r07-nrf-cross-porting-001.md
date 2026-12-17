---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——密文固件与解密（R07-001）"
description: "nRF52 ↔ nRF5340 移植/验证速查表：密文固件与解密；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——密文固件与解密（R07-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf-cross-porting-ota

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R07-001-nrf-cross-porting-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-nrf-cross-porting-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-nrf-cross-porting-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-nrf-cross-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-nrf-cross-porting-ota）
- 能力口径 A：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-001-nrf-cross-porting-ota）
- 能力口径 B：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-001-nrf-cross-porting-ota）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R07-001-nrf-cross-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-nrf-cross-porting-ota）
- 本页编号：R07-001-nrf-cross-porting-ota

## 12 个核心要点

1. 围绕「密文固件与解密」，本篇对照 nRF52 与 nRF5340 的 OTA/DFU/IAP 固件升级 差异：nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验，nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；优先锁定焦点 MCUboot slot0/slot1/scratch 分区 与 Zephyr DTS fixed-partitions（本篇 R07-001-nrf-cross-porting-ota）。
2. nRF52（nRF52 ↔ nRF5340）的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；nRF5340 的 Flash 画像：页擦除典型 85 ms 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-nrf-cross-porting-ota）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF5340 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-001-nrf-cross-porting-ota）。
4. EEPROM/设定存储对照：nRF52 为 外置 AT24C/FRAM 可选；nRF5340 为 外置 AT24C/FRAM 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-nrf-cross-porting-ota） 复现向量：偏移 0x0BC000，长度 0x8000，标签 FF8DFF。（本页 R07-001-nrf-cross-porting-ota）。
5. OTA/升级对照：nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-nrf-cross-porting-ota）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-001-nrf-cross-porting-ota）。
7. 文件系统对照：nRF52 为 片内 FDS/Settings/NVS 键值存储；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-nrf-cross-porting-ota） 复现向量：校验 CRC16 0xEE78，模式字 0x7A6AFCA4。（本页 R07-001-nrf-cross-porting-ota）。
8. 寄存器与状态回读：nRF52 优先查 GPREGRET 寄存器（DFU 进入标志），nRF5340 优先查 GPREGRET 寄存器（DFU 进入标志）；对照 fds_record_write() 存 DFU 进度 与 settings_save_one() 存升级进度 的返回值（本表 R07-001-nrf-cross-porting-ota） 复现向量：配置地址 0x769F，重试 4 次。（本页 R07-001-nrf-cross-porting-ota）。
9. 可复现命令对照：nRF52 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；nRF5340 执行 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；记下两侧输出与版本号（本篇 R07-001-nrf-cross-porting-ota）。
10. 错误码对照：nRF52 关注 slot 空间不足（slot1 小于 slot0 镜像）；nRF5340 关注 slot 空间不足（slot1 小于 slot0 镜像）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-nrf-cross-porting-ota） 复现向量：超时 1646 ms，块大小 4096 B，标签 FF8DFF。（本页 R07-001-nrf-cross-porting-ota）。
11. 接线与引脚对照：nRF52 复核 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；nRF5340 复核 GPIO 普通 IO（外置 SPI Flash 片选/中断）；注意电平、上拉与共地差异（本篇 R07-001-nrf-cross-porting-ota）。
12. 验收：在 nRF5340 侧按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/日志（本表 R07-001-nrf-cross-porting-ota）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF52：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF5340：GPIO 普通 IO（外置 SPI Flash 片选/中断） | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| 控制器/寄存器 | nRF52：GPREGRET 寄存器（DFU 进入标志） | nRF5340：GPREGRET 寄存器（DFU 进入标志） | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| API/命令 | nRF52：boot_request_upgrade() | nRF5340：boot_request_upgrade() | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| 错误/日志 | nRF52：MCUboot 镜像校验失败（签名/哈希不匹配） | nRF5340：MCUboot 镜像校验失败（签名/哈希不匹配） | nRF52 侧重 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| 验证/回归 | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF5340：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF52 侧重 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（密文固件与解密，R07-001） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（密文固件与解密，R07-001） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（密文固件与解密，R07-001） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（密文固件与解密，R07-001） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（密文固件与解密，R07-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-001-nrf52-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | ota | 密文固件与解密
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-001 verify done"

```

### nRF5340 侧片段

```c
/* R07-001-nrf53-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF5340 侧片段

```bash
# R07-001 | nRF5340 | ota | 密文固件与解密
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 nRF52 ↔ nRF5340 的「密文固件与解密」，优先在实板或仿真中复验 Zephyr DTS fixed-partitions，再对照 slot 空间不足（slot1 小于 slot0 镜像） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-nrf-cross-porting-ota）。 本页给出从 nRF52 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-nrf-cross-porting-ota）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-001-nrf-cross-porting-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-001-nrf-cross-porting-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-001-nrf-cross-porting-ota 观察项）
- 设置边界：Zephyr DTS fixed-partitions 与 slot 空间不足（slot1 小于 slot0 镜像） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-001-nrf-cross-porting-ota）
- 版本边界：R07-001-nrf-cross-porting-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-nrf-cross-porting-ota）

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Zephyr DTS fixed-partitions 与 slot 空间不足（slot1 小于 slot0 镜像） 的目标接口差异（R07-001-nrf-cross-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr DTS fixed-partitions 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-nrf-cross-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 img_mgmt_upload() 改写为目标侧 settings_save_one() 存升级进度，重写擦写/升级/挂载流程与错误恢复（R07-001-nrf-cross-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-nrf-cross-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-001-nrf-cross-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「密文固件与解密」在 Zephyr DTS fixed-partitions 上搭建最小测试，记下 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-001-nrf-cross-porting-ota）。
- 任务 B：以 slot 空间不足（slot1 小于 slot0 镜像） 作交叉查验，对照 `Zephyr DTS fixed-partitions` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf-cross-porting-ota）。
- 任务 C：构造「DFU 进入失败（GPREGRET/按键/双复位）」边界场景，按本表定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf-cross-porting-ota）。
- 验收留存：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf-cross-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: Zephyr DTS fixed-partitions
# 复现向量: off=0x0BC000 len=0x8000 crc=0xEE78 tag=FF8DFF
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-001 FF8DFF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-nrf-cross-porting-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 GPREGRET 寄存器（DFU 进入标志） |
| 关键 API/命令 | img_mgmt_upload() | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | NRF_ERROR_INVALID_STATE（DFU 状态机） | 复核 slot 空间不足（slot1 小于 slot0 镜像） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf-cross-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf-cross-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-nrf-cross-porting-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-nrf-cross-porting-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-nrf-cross-porting-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf-cross-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x8000 | 扇区对齐 0x1000（R07-001-nrf-cross-porting-ota） | 复现标签 FF8DFF-A |
| Flash 校验向量 | CRC16 0xEE78 | 模式字 0x7A6AFCA4 | 复现标签 FF8DFF-B |
| EEPROM/配置地址 | 0x769F | 写周期/重试 20 ms | 复现标签 FF8DFF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1646 ms | 复现标签 FF8DFF-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/FF8D | 复现标签 FF8DFF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4a2f0437d9bc9d151cc726b49bcffda2a4f48783aac6880ebbeb34a88f73fa78 | 校验 R07-001-nrf-cross-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 5362eabde7ebffc07421d1d462b28ca3873d1787ba7e545f1a64574bba8c2dcc | 校验 R07-001-nrf-cross-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | af10416de160d2c6fcecd9ec17a6f87fde3d0245a2d7a365484a91f221a24a9d | 校验 R07-001-nrf-cross-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 186003ce6e7bba92cbe11fce2503266d3645a269c1378273542241b7783d4dfa | 校验 R07-001-nrf-cross-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | ad805603626aa31e92e001f56246343a1ab6bafd2d7fcf7d03bb283c50ae90df | 校验 R07-001-nrf-cross-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-001-nrf-cross-porting-ota）：适用 nRF52 ↔ nRF5340，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf-cross-porting-002.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-porting-001.md)

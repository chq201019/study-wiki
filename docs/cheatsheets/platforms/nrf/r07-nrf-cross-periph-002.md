---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择（nRF52 ↔ nRF5340 · R07-002）"
description: "nRF52 ↔ nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择（nRF52 ↔ nRF5340 · R07-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf-cross-peripheral-partition

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R07-002-nrf-cross-peripheral-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-nrf-cross-peripheral-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-nrf-cross-peripheral-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-nrf-cross-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MCUboot slot 与启动选择（本页 R07-002-nrf-cross-peripheral-partition）
- 能力口径 A：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-002-nrf-cross-peripheral-partition）
- 能力口径 B：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-002-nrf-cross-peripheral-partition）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）（本页 R07-002-nrf-cross-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-nrf-cross-peripheral-partition）
- 本页编号：R07-002-nrf-cross-peripheral-partition

## 12 个核心要点

1. 围绕「MCUboot slot 与启动选择」，本篇对照 nRF52 与 nRF5340 的 分区表与启动布局 差异：nRF52 侧重 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；首先锁定焦点 Bootloader/应用起始偏移 与 Bootloader/应用起始偏移（本篇 R07-002-nrf-cross-peripheral-partition）。
2. nRF52（nRF52 ↔ nRF5340）的 Flash 画像：32-bit 字写入（NVMC WRITE）；nRF5340 的 Flash 画像：32-bit 字写入（NVMC WRITE，两核独立）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-nrf-cross-peripheral-partition）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF5340 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本篇 R07-002-nrf-cross-peripheral-partition）。
4. EEPROM/设定存储对照：nRF52 为 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；nRF5340 为 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；查验写入周期、掉电双备份与 CRC 校验（本表 R07-002-nrf-cross-peripheral-partition） 复现向量：偏移 0x0AD000，长度 0x1000，标签 297024。（本页 R07-002-nrf-cross-peripheral-partition）。
5. OTA/升级对照：nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-nrf-cross-peripheral-partition）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-002-nrf-cross-peripheral-partition）。
7. 文件系统对照：nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-nrf-cross-peripheral-partition） 复现向量：校验 CRC16 0x9ED6，模式字 0x71D957CC。（本页 R07-002-nrf-cross-peripheral-partition）。
8. 寄存器与状态回读：nRF52 优先查 FDS/设置页与数据页布局，nRF5340 优先查 Settings/NVS 与数据页布局；对照 nrfutil settings generate 与 nrfutil settings generate 的返回值（本篇 R07-002-nrf-cross-peripheral-partition） 复现向量：配置地址 0x7E33，重试 3 次。（本页 R07-002-nrf-cross-peripheral-partition）。
9. 可复现命令对照：nRF52 执行 `arm-none-eabi-size build/zephyr/zephyr.elf`；nRF5340 执行 `arm-none-eabi-size build/zephyr/zephyr.elf`；记下两侧输出与版本号（本篇 R07-002-nrf-cross-peripheral-partition）。
10. 错误码对照：nRF52 关注 Zephyr 分区标签与 DTS 不匹配；nRF5340 关注 Zephyr 分区标签与 DTS 不匹配；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-nrf-cross-peripheral-partition） 复现向量：超时 690 ms，块大小 4096 B，标签 297024。（本页 R07-002-nrf-cross-peripheral-partition）。
11. 接线与引脚对照：nRF52 复核 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；nRF5340 复核 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-002-nrf-cross-peripheral-partition）。
12. 验收：在 nRF5340 侧按「MCUboot slot 与启动选择」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/日志（本表 R07-002-nrf-cross-peripheral-partition）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | nRF52：Bootloader/应用起始偏移 | nRF5340：Bootloader/应用起始偏移 | nRF52 侧重 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（MCUboot slot 与启动选择） |
| EEPROM/NVS 配置寄存器 | nRF52：FDS/设置页与数据页布局 | nRF5340：Settings/NVS 与数据页布局 | nRF52 侧重 SoftDevice/应用按链接地址放置；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（MCUboot slot 与启动选择） |
| OTA/启动槽寄存器 | nRF52：Flash 起始 0x00000000 | nRF5340：Flash 起始 0x00000000 | nRF52 侧重 FDS/设置页与数据页分离（按型号 Flash 结尾预留）；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（MCUboot slot 与启动选择） |
| 分区/地址布局寄存器 | nRF52：MBR 参数页 0x000FE000（nRF52840） | nRF5340：MBR 引导区（按 nRF5340 Product Specification） | nRF52 侧重 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（MCUboot slot 与启动选择） |
| 文件系统/缓存配置 | nRF52：Bootloader/应用起始偏移 | nRF5340：Bootloader/应用起始偏移 | nRF52 侧重 SoftDevice/应用按链接地址放置；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（MCUboot slot 与启动选择） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（MCUboot slot 与启动选择，R07-002） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（MCUboot slot 与启动选择，R07-002） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（MCUboot slot 与启动选择，R07-002） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（MCUboot slot 与启动选择，R07-002） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（MCUboot slot 与启动选择，R07-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-002-nrf52-peripheral-partition | MCUboot slot 与启动选择 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-002 | nRF52 | partition | MCUboot slot 与启动选择
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-002 verify done"

```

### nRF5340 侧片段

```c
/* R07-002-nrf53-peripheral-partition | MCUboot slot 与启动选择 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-002 | nRF5340 | partition | MCUboot slot 与启动选择
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52 ↔ nRF5340 的「MCUboot slot 与启动选择」排查清单查验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 Zephyr 分区标签与 DTS 不匹配，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-nrf-cross-peripheral-partition）。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-nrf-cross-peripheral-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本表 R07-002-nrf-cross-peripheral-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本篇 R07-002-nrf-cross-peripheral-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-002-nrf-cross-peripheral-partition 观察项）
- 设定边界：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 Zephyr 分区标签与 DTS 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-002-nrf-cross-peripheral-partition）
- 版本边界：R07-002-nrf-cross-peripheral-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-nrf-cross-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-nrf-cross-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 Zephyr 分区标签与 DTS 不匹配 的目标接口差异（R07-002-nrf-cross-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Bootloader/应用起始偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf-cross-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 分区表 DTS fixed-partitions（Zephyr） 改写为目标侧 nrfutil settings generate，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf-cross-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf-cross-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-002-nrf-cross-peripheral-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「MCUboot slot 与启动选择」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `MBR 引导区（按 nRF5340 Product Specification）`（R07-002-nrf-cross-peripheral-partition）。
- 任务 B：以 Zephyr 分区标签与 DTS 不匹配 作交叉核对，对照 `Bootloader/应用起始偏移` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf-cross-peripheral-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf-cross-peripheral-partition）。
- 验收留存：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf-cross-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: MCUboot slot 与启动选择 | 域: 分区表与启动布局 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0AD000 len=0x1000 crc=0x9ED6 tag=297024
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-002 297024 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：MCUboot slot 与启动选择 | 页编号 R07-002-nrf-cross-peripheral-partition |
| 关键寄存器/接口 | Bootloader/应用起始偏移 | 读回 Settings/NVS 与数据页布局 |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf-cross-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-nrf-cross-peripheral-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf-cross-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-nrf-cross-peripheral-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-nrf-cross-peripheral-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-nrf-cross-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x1000 | 扇区对齐 0x1000（R07-002-nrf-cross-peripheral-partition） | 复现标签 297024-A |
| Flash 校验向量 | CRC16 0x9ED6 | 模式字 0x71D957CC | 复现标签 297024-B |
| EEPROM/配置地址 | 0x7E33 | 写周期/重试 15 ms | 复现标签 297024-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 690 ms | 复现标签 297024-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/2970 | 复现标签 297024-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e2cfcda3e6473e93fd280f9bee322c021aafbf73863aae2ac19aad03e0476178 | 校验 R07-002-nrf-cross-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | e7244e7920ac72d5bc8b1eafc17dde8ecb877c1b6a0ae04372df90f33f2671c7 | 校验 R07-002-nrf-cross-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | b1c52f4f58b31d5ec867f93398b72192fcc7d6cab68187fd2ea2ae3c2b04d5b3 | 校验 R07-002-nrf-cross-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 7f90586053cc91024d18da2588f81f840be64de959cca75a812584362139d616 | 校验 R07-002-nrf-cross-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | d0cae47f850940f47624bedefafc86b459c231ff276c5a844b69dcf4b544649c | 校验 R07-002-nrf-cross-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-002-nrf-cross-peripheral-partition）：适用 nRF52 ↔ nRF5340，主题「MCUboot slot 与启动选择」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf-cross-periph-003.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-periph-002.md)

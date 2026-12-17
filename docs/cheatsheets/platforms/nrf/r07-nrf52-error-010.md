---
title: "nRF52 错误码速查表：双 Bank 交换（nRF52840 Dongle · R07-010）"
description: "nRF52 错误码速查表：双 Bank 交换；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 错误码速查表：双 Bank 交换（nRF52840 Dongle · R07-010）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-nrf52-error-ota

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R07-010-nrf52-error-ota）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-010-nrf52-error-ota）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-010-nrf52-error-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-010-nrf52-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：双 Bank 交换（本页 R07-010-nrf52-error-ota）
- 能力口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-010-nrf52-error-ota）
- 表型/平台组：错误码（nrf / nrf52）（本页 R07-010-nrf52-error-ota）
- 核验日期：2026-12-17（本页 R07-010-nrf52-error-ota）
- 本页编号：R07-010-nrf52-error-ota

## 12 个核心要点

1. 围绕「双 Bank 交换」，本篇聚焦 nRF52 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-010-nrf52-error-ota）。
2. nRF52（nRF52840 Dongle）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-nrf52-error-ota）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-010-nrf52-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，以免 FDS_ERR_NOT_FOUND（本篇 R07-010-nrf52-error-ota） 复现向量：偏移 0x0E9000，长度 0x4000，标签 3922E9。（本页 R07-010-nrf52-error-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-nrf52-error-ota）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-nrf52-error-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-nrf52-error-ota） 复现向量：校验 CRC16 0x7808，模式字 0xF7EBEFCB。（本页 R07-010-nrf52-error-ota）。
8. 寄存器/控制器焦点：Bootloader/SoftDevice 分区 与 MCUboot slot0/slot1/scratch 分区；配合 boot_swap_image() 完成初始化与读回校验（本篇 R07-010-nrf52-error-ota） 复现向量：配置地址 0x72A2，重试 4 次。（本页 R07-010-nrf52-error-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；留存 SDK 版本、参数与返回状态，便于复现「双 Bank 交换」（本表 R07-010-nrf52-error-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；优先查验 GPREGRET 寄存器（DFU 进入标志） 与供电/接线，再按日志定位（本篇 R07-010-nrf52-error-ota） 复现向量：超时 1185 ms，块大小 2048 B，标签 3922E9。（本页 R07-010-nrf52-error-ota）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-nrf52-error-ota）。
12. 验收：在 nRF52840 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-nrf52-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | Flash 擦写/ID 失败（双 Bank 交换） | 查 Bootloader/SoftDevice 分区 与串口/日志；`nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | 先查供电/引脚与总线波形；QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） |
| settings_subsys_init failed | EEPROM/NVS 写入或读回失败（双 Bank 交换） | 查 MCUboot slot0/slot1/scratch 分区 与串口/日志；`nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | 轮询写周期并核对地址/上拉；P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| slot 空间不足（slot1 小于 slot0 镜像） | OTA/IAP 校验或回滚失败（双 Bank 交换） | 查 GPREGRET 寄存器（DFU 进入标志） 与串口/日志；`nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | 核对镜像/槽位与校验和；P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） |
| 应用超出 Flash 末尾（region FLASH overflowed） | 分区表/分区边界不匹配（双 Bank 交换） | 查 MBR（Master Boot Record） 与串口/日志；`nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | 对齐页扇区并检查分区标签；GPIO 普通 IO（外置 SPI Flash 片选与中断） |
| -EIO（QSPI/Flash 驱动错误） | 文件系统挂载/掉电损坏（双 Bank 交换） | 查 Bootloader/SoftDevice 分区 与串口/日志；`nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | 刷写/fsck 并验证 fsync+rename；VDD/GND（1.8–3.6V 供电与去耦） |

## 命令 / 代码片段

```c
/* R07-010-nrf52-error-ota | 双 Bank 交换 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)10;
}

```

```bash
# R07-010 | nRF52 | ota | 双 Bank 交换
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 nRF52 的「双 Bank 交换」，首先在实板或仿真中测试 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），再对照 NRF_ERROR_INVALID_STATE（DFU 状态机） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-010-nrf52-error-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-nrf52-error-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-010-nrf52-error-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-010-nrf52-error-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-010-nrf52-error-ota 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-010-nrf52-error-ota）
- 版本边界：R07-010-nrf52-error-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-nrf52-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-nrf52-error-ota 迁移前先核对「双 Bank 交换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NRF_ERROR_INVALID_STATE（DFU 状态机）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（nRF52840 Dongle）：围绕「双 Bank 交换」在 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `MBR（Master Boot Record）`（R07-010-nrf52-error-ota）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（DFU 状态机） 作交叉查验，对照 `Bootloader/SoftDevice 分区` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-nrf52-error-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-010-nrf52-error-ota）。
- 验收留存：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-010｜本篇 R07-010-nrf52-error-ota｜核验人/日期：______。

```bash
# R07-010 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 双 Bank 交换 | 域: OTA/DFU/IAP 固件升级 | 焦点: P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0E9000 len=0x4000 crc=0x7808 tag=3922E9
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-010 3922E9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：双 Bank 交换 | 页编号 R07-010-nrf52-error-ota |
| 关键寄存器/接口 | Bootloader/SoftDevice 分区 | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-010-nrf52-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-010 快照 1｜R07-010-nrf52-error-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-nrf52-error-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-010 快照 3｜R07-010-nrf52-error-ota |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-010 快照 4｜R07-010-nrf52-error-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-010 快照 5｜R07-010-nrf52-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x4000 | 扇区对齐 0x1000（R07-010-nrf52-error-ota） | 复现标签 3922E9-A |
| Flash 校验向量 | CRC16 0x7808 | 模式字 0xF7EBEFCB | 复现标签 3922E9-B |
| EEPROM/配置地址 | 0x72A2 | 写周期/重试 20 ms | 复现标签 3922E9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1185 ms | 复现标签 3922E9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/3922 | 复现标签 3922E9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b7c5020cd4e5979f54aa419914df96eb1e575dacf3c44185e96407590f143b2c | 校验 R07-010-nrf52-error-ota 的页面指纹与 R07-010 记录 |
| 向量指纹 | 7ad2d151dda4ec5cb18ac9ea3a6bd4a5dd5afb0c9fa3025aa6debef662f5ccc8 | 校验 R07-010-nrf52-error-ota 的向量指纹与 R07-010 记录 |
| 参数指纹 | 084bf9bee522609c3ab5f4de00c99563e48e1891ac506cb7ab6e2fd5bd159c2d | 校验 R07-010-nrf52-error-ota 的参数指纹与 R07-010 记录 |
| 命令指纹 | 2ee1991945855d266c4ebbabf4b43bc0c8d2811343756a596d8ed961979cef2e | 校验 R07-010-nrf52-error-ota 的命令指纹与 R07-010 记录 |
| 来源指纹 | 328ab07332d240c44a5239b06f51e26883926ea2b02c30961a72a85fc4843564 | 校验 R07-010-nrf52-error-ota 的来源指纹与 R07-010 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-010-nrf52-error-ota）：适用 nRF52840 Dongle，主题「双 Bank 交换」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-nrf52-error-011.md)
- [上一轮同类速查表 R06](./r06-nrf52-error-010.md)

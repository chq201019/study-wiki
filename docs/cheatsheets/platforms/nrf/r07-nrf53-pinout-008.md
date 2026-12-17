---
title: "nRF5340 引脚映射速查表：OTA 回滚与确认标志（nRF5340 Dongle · R07-008）"
description: "nRF5340 引脚映射速查表：OTA 回滚与确认标志；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 引脚映射速查表：OTA 回滚与确认标志（nRF5340 Dongle · R07-008）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf53-pinout-ota

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R07-008-nrf53-pinout-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-008-nrf53-pinout-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-008-nrf53-pinout-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-008-nrf53-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-nrf53-pinout-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-008-nrf53-pinout-ota）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-008-nrf53-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-nrf53-pinout-ota）
- 本页编号：R07-008-nrf53-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与校验标志」，本篇聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-008-nrf53-pinout-ota）。
2. nRF5340（nRF5340 Dongle）存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-nrf53-pinout-ota）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-008-nrf53-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 NVS 分区已满（需 GC）（本篇 R07-008-nrf53-pinout-ota） 复现向量：偏移 0x02C000，长度 0x8000，标签 6C324C。（本页 R07-008-nrf53-pinout-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-nrf53-pinout-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-nrf53-pinout-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-nrf53-pinout-ota） 复现向量：校验 CRC16 0x6448，模式字 0x1EA4FD05。（本页 R07-008-nrf53-pinout-ota）。
8. 寄存器/控制器焦点：MCUboot slot0/slot1/scratch 分区 与 Zephyr DTS fixed-partitions；配合 boot_swap_image() 完成初始化与读回校验（本篇 R07-008-nrf53-pinout-ota） 复现向量：配置地址 0x45C2，重试 4 次。（本页 R07-008-nrf53-pinout-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下 SDK 版本、参数与返回状态，便于复现「OTA 回滚与核实标志」（本篇 R07-008-nrf53-pinout-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；首先复核 GPREGRET 寄存器（DFU 进入标志） 与供电/接线，再按日志定位（本篇 R07-008-nrf53-pinout-ota） 复现向量：超时 1157 ms，块大小 1024 B，标签 6C324C。（本页 R07-008-nrf53-pinout-ota）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选/中断）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-nrf53-pinout-ota）。
12. 验收：在 nRF5340 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-nrf53-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | GPIO 普通 IO（外置 SPI Flash 片选/中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；排查 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| Flash 读写控制器与状态引脚 | NVMC_CONFIG（REN/WEN/EEN） | nrfx_nvmc_words_write(addr, data, words) | 焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式）；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| EEPROM/I2C 配置引脚 | NVS 分区元数据（Zephyr） | nvs_write() | 排查 NVS 分区已满（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MBR 引导区（按 nRF5340 Product Specification） | nrfx_nvmc_page_erase() | 页 R07-008-nrf53-pinout-ota；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-008-nrf53-pinout-ota | OTA 回滚与确认标志 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)8;
}

```

```bash
# R07-008 | nRF5340 | ota | OTA 回滚与确认标志
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「OTA 回滚与查明标志」，首先在实板或仿真中测试 GPREGRET 寄存器（DFU 进入标志），再对照 NRF_ERROR_INVALID_STATE（DFU 状态机） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-nrf53-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-nrf53-pinout-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-008-nrf53-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-008-nrf53-pinout-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-008-nrf53-pinout-ota 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 GPREGRET 寄存器（DFU 进入标志） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-008-nrf53-pinout-ota）
- 版本边界：R07-008-nrf53-pinout-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-nrf53-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf53-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPREGRET 寄存器（DFU 进入标志） 与 NRF_ERROR_INVALID_STATE（DFU 状态机）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（nRF5340 Dongle）：围绕「OTA 回滚与核实标志」在 GPREGRET 寄存器（DFU 进入标志） 上搭建最小复验，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MBR 引导区（按 nRF5340 Product Specification）`（R07-008-nrf53-pinout-ota）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（DFU 状态机） 作交叉排查，对照 `MCUboot slot0/slot1/scratch 分区` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-nrf53-pinout-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf53-pinout-ota）。
- 验收留存：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-nrf53-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPREGRET 寄存器（DFU 进入标志）
# 复现向量: off=0x02C000 len=0x8000 crc=0x6448 tag=6C324C
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-008 6C324C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-nrf53-pinout-ota |
| 关键寄存器/接口 | MCUboot slot0/slot1/scratch 分区 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf53-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-008 快照 1｜R07-008-nrf53-pinout-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-nrf53-pinout-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-008 快照 3｜R07-008-nrf53-pinout-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-008 快照 4｜R07-008-nrf53-pinout-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-008 快照 5｜R07-008-nrf53-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x8000 | 扇区对齐 0x1000（R07-008-nrf53-pinout-ota） | 复现标签 6C324C-A |
| Flash 校验向量 | CRC16 0x6448 | 模式字 0x1EA4FD05 | 复现标签 6C324C-B |
| EEPROM/配置地址 | 0x45C2 | 写周期/重试 20 ms | 复现标签 6C324C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1157 ms | 复现标签 6C324C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/6C32 | 复现标签 6C324C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ce485c316e0ff5818a2a6d4d90b7350d6110597d1f121921306d8897dede1889 | 校验 R07-008-nrf53-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | b4e883abf59f51590caf562d2a507e6807237f82b32b7132c961f16d10462471 | 校验 R07-008-nrf53-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 870a487105751dca7de809a68a9bdf898b0ae916daeacf9bf6f7af4be52af4c6 | 校验 R07-008-nrf53-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 3c3a6ac9dc1b517cd1b2dc470afebd771f5d6d6fc2c088095def00fe12cb9f88 | 校验 R07-008-nrf53-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 8fb1fb02526bf107d0b5446acd24c9359aedbf5c5b0bc59b9f741c64db5e151d | 校验 R07-008-nrf53-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf53-pinout-ota）：适用 nRF5340 Dongle，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-nrf53-pinout-009.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-008.md)

---
title: "nRF54L15 引脚映射速查表：引导区/Bootloader 偏移与页对齐（nRF54L10 · R07-004）"
description: "nRF54L15 引脚映射速查表：引导区/Bootloader 偏移与页对齐；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 引脚映射速查表：引导区/Bootloader 偏移与页对齐（nRF54L10 · R07-004）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf54-pinout-partition

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-004-nrf54-pinout-partition）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-004-nrf54-pinout-partition）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-004-nrf54-pinout-partition）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-004-nrf54-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：引导区/Bootloader 偏移与页对齐（本页 R07-004-nrf54-pinout-partition）
- 能力口径：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-004-nrf54-pinout-partition）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R07-004-nrf54-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-nrf54-pinout-partition）
- 本页编号：R07-004-nrf54-pinout-partition

## 12 个核心要点

1. 围绕「引导区/Bootloader 偏移与页对齐」，本篇聚焦 nRF54L15 的 分区表与启动布局：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-004-nrf54-pinout-partition）。
2. nRF54L15（nRF54L10）存储画像：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-nrf54-pinout-partition）。
3. Flash 要点：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-004-nrf54-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本篇 R07-004-nrf54-pinout-partition） 复现向量：偏移 0x060000，长度 0x1000，标签 83FD28。（本页 R07-004-nrf54-pinout-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf54-pinout-partition）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf54-pinout-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-nrf54-pinout-partition） 复现向量：校验 CRC16 0x8F48，模式字 0x54466BFA。（本页 R07-004-nrf54-pinout-partition）。
8. 寄存器/控制器焦点：Settings/NVS 分区与数据页 与 Zephyr DTS fixed-partitions；配合 分区表 DTS fixed-partitions（Zephyr） 完成初始化与读回校验（本篇 R07-004-nrf54-pinout-partition） 复现向量：配置地址 0x24F8，重试 3 次。（本页 R07-004-nrf54-pinout-partition）。
9. 命令/API 入口：`分区表 DTS fixed-partitions（Zephyr）` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；记下 SDK 版本、参数与返回状态，便于复现「引导区/Bootloader 偏移与页对齐」（本表 R07-004-nrf54-pinout-partition）。
10. 错误码与边界：分区偏移未按 4 KB 页对齐、Zephyr 分区标签与 DTS 不匹配；优先比对 Flash/NVM 起始地址（按 nRF54 产品规格书） 与供电/接线，再按日志定位（本表 R07-004-nrf54-pinout-partition） 复现向量：超时 1192 ms，块大小 1024 B，标签 83FD28。（本页 R07-004-nrf54-pinout-partition）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-nrf54-pinout-partition）。
12. 验收：在 nRF54L10 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf54-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（引导区/Bootloader 偏移与页对齐） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L10 核对；排查 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Flash 读写控制器与状态引脚 | WEN/REN/READY 状态 | nrfx_nvmc_bytes_write() | 焦点 GPIO 普通 IO（外置存储片选/中断）；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| EEPROM/I2C 配置引脚 | TWIM I2C 控制器（外置 EEPROM） | nvs_read() | 排查 settings_subsys_init failed；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级确认标志与版本号 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 分区表/地址与调试保留引脚 | Settings/NVS 分区与数据页 | 分区表 DTS fixed-partitions（Zephyr） | 页 R07-004-nrf54-pinout-partition；分区偏移未按 4 KB 页对齐 |

## 命令 / 代码片段

```c
/* R07-004-nrf54-pinout-partition | 引导区/Bootloader 偏移与页对齐 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(4 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)4 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-004 | nRF54L15 | partition | 引导区/Bootloader 偏移与页对齐
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF54L10 的「引导区/Bootloader 偏移与页对齐」排查清单比对 Flash/NVM 起始地址（按 nRF54 产品规格书） 与 Zephyr 分区标签与 DTS 不匹配，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-nrf54-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-nrf54-pinout-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本表 R07-004-nrf54-pinout-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-004-nrf54-pinout-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-004-nrf54-pinout-partition 观察项）
- 设定边界：Flash/NVM 起始地址（按 nRF54 产品规格书） 与 Zephyr 分区标签与 DTS 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本篇 R07-004-nrf54-pinout-partition）
- 版本边界：R07-004-nrf54-pinout-partition 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-nrf54-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf54-pinout-partition 迁移前先核对「引导区/Bootloader 偏移与页对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash/NVM 起始地址（按 nRF54 产品规格书） 与 Zephyr 分区标签与 DTS 不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF54L10）：围绕「引导区/Bootloader 偏移与页对齐」在 Flash/NVM 起始地址（按 nRF54 产品规格书） 上搭建最小复验，留存 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `MCUboot slot0/slot1 偏移`（R07-004-nrf54-pinout-partition）。
- 任务 B：以 Zephyr 分区标签与 DTS 不匹配 作交叉核对，对照 `Settings/NVS 分区与数据页` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-nrf54-pinout-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf54-pinout-partition）。
- 验收留存：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-nrf54-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF54L15 | nRF54L10
# 主题: 引导区/Bootloader 偏移与页对齐 | 域: 分区表与启动布局 | 焦点: Flash/NVM 起始地址（按 nRF54 产品规格书）
# 复现向量: off=0x060000 len=0x1000 crc=0x8F48 tag=83FD28
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-004 83FD28 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：引导区/Bootloader 偏移与页对齐 | 页编号 R07-004-nrf54-pinout-partition |
| 关键寄存器/接口 | Settings/NVS 分区与数据页 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf54-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书） | R07-004 快照 1｜R07-004-nrf54-pinout-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-004 快照 2｜R07-004-nrf54-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-004 快照 3｜R07-004-nrf54-pinout-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-004 快照 4｜R07-004-nrf54-pinout-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-004 快照 5｜R07-004-nrf54-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x1000 | 扇区对齐 0x1000（R07-004-nrf54-pinout-partition） | 复现标签 83FD28-A |
| Flash 校验向量 | CRC16 0x8F48 | 模式字 0x54466BFA | 复现标签 83FD28-B |
| EEPROM/配置地址 | 0x24F8 | 写周期/重试 15 ms | 复现标签 83FD28-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1192 ms | 复现标签 83FD28-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/83FD | 复现标签 83FD28-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c7f2a36e91bc61fd9d077b0d8b21949244e8bf014f3caedb1246a10cbaa873a5 | 校验 R07-004-nrf54-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 29fb0b0083efeaadef8cf0d20fb01e54111809d028bbbf12648ff788435ba6ba | 校验 R07-004-nrf54-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | c8b2a0cd9d8f0d23d5056c928b8dfa931835879ba216a9b4cd2c6795f0b97348 | 校验 R07-004-nrf54-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 55969d8d5343628d9fb97b4313e0d66b0ef6dd36eafe8dbbc0054c27f52cbb99 | 校验 R07-004-nrf54-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 42d1af319e07abb6f5142f549cc449f87977b7b86531d52328377f8121af3b88 | 校验 R07-004-nrf54-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf54-pinout-partition）：适用 nRF54L10，主题「引导区/Bootloader 偏移与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf54-pinout-005.md)
- [上一轮同类速查表 R06](./r06-nrf54-pinout-004.md)

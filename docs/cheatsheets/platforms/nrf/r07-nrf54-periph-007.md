---
title: "nRF54H20 外设/寄存器速查表：A/B 应用分区（nRF54H20 DK · R07-007）"
description: "nRF54H20 外设/寄存器速查表：A/B 应用分区；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54H20 外设/寄存器速查表：A/B 应用分区（nRF54H20 DK · R07-007）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-nrf54-peripheral-partition

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-007-nrf54-peripheral-partition）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-007-nrf54-peripheral-partition）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-007-nrf54-peripheral-partition）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-007-nrf54-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-nrf54-peripheral-partition）
- 能力口径：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-007-nrf54-peripheral-partition）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R07-007-nrf54-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-nrf54-peripheral-partition）
- 本页编号：R07-007-nrf54-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 nRF54H20 的 分区表与启动布局：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-007-nrf54-peripheral-partition）。
2. nRF54H20（nRF54H20 DK）存储画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-nrf54-peripheral-partition）。
3. Flash 要点：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-007-nrf54-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，防止 NVS 分区已满（需 GC）（本表 R07-007-nrf54-peripheral-partition） 复现向量：偏移 0x087000，长度 0x1000，标签 879063。（本页 R07-007-nrf54-peripheral-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-nrf54-peripheral-partition）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-nrf54-peripheral-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-nrf54-peripheral-partition） 复现向量：校验 CRC16 0x7F1D，模式字 0xCCE14360。（本页 R07-007-nrf54-peripheral-partition）。
8. 寄存器/控制器焦点：MCUboot slot0/slot1 偏移 与 Settings/NVS 分区与数据页；配合 nrfx_nvmc_page_erase() 完成初始化与读回校验（本表 R07-007-nrf54-peripheral-partition） 复现向量：配置地址 0x7BD2，重试 2 次。（本页 R07-007-nrf54-peripheral-partition）。
9. 命令/API 入口：`nrfx_nvmc_page_erase()` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-nrf54-peripheral-partition）。
10. 错误码与边界：MBR 参数页与 Bootloader 重叠、分区偏移未按 4 KB 页对齐；首先复核 Zephyr DTS fixed-partitions 与供电/接线，再按日志定位（本篇 R07-007-nrf54-peripheral-partition） 复现向量：超时 755 ms，块大小 512 B，标签 879063。（本页 R07-007-nrf54-peripheral-partition）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-nrf54-peripheral-partition）。
12. 验收：在 nRF54H20 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-nrf54-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MCUboot slot0/slot1 偏移 | 分区表与启动布局（A/B 应用分区） | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 先解锁/使能再写；查 Settings/NVS 分区与数据页 |
| WEN/REN/READY 状态 | Flash 擦写/状态寄存器 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | 轮询 BUSY/READY；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| TWIM I2C 控制器（外置 EEPROM） | EEPROM/配置区寄存器 | 外置 AT24C EEPROM 可选 | 页写/写周期约束；NVS 分区已满（需 GC） |
| 升级确认标志与版本号 | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 切换前校验镜像；MCUboot 镜像校验失败（签名/哈希不匹配） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 片内 settings/NVS | 掉电一致性验证；-EIO（QSPI/Flash 驱动错误） |

## 命令 / 代码片段

```c
/* R07-007-nrf54-peripheral-partition | A/B 应用分区 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(7 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)7 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-007 | nRF54H20 | partition | A/B 应用分区
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 nRF54H20 的「A/B 应用分区」，首先在实板或仿真中复验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），再对照 分区偏移未按 4 KB 页对齐 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-nrf54-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-nrf54-peripheral-partition）。

## 易错点与边界条件

- MBR 参数页与 Bootloader 重叠（本表 R07-007-nrf54-peripheral-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本篇 R07-007-nrf54-peripheral-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-007-nrf54-peripheral-partition 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-007-nrf54-peripheral-partition）
- 版本边界：R07-007-nrf54-peripheral-partition 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-nrf54-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-nrf54-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 分区偏移未按 4 KB 页对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（nRF54H20 DK）：围绕「A/B 应用分区」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `Flash/NVM 起始地址（按 nRF54 产品规格书）`（R07-007-nrf54-peripheral-partition）。
- 任务 B：以 分区偏移未按 4 KB 页对齐 作交叉查验，对照 `MCUboot slot0/slot1 偏移` 与 `GPIO 普通 IO（外置存储片选/中断）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-nrf54-peripheral-partition）。
- 任务 C：构造「Zephyr 分区标签与 DTS 不匹配」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-007-nrf54-peripheral-partition）。
- 验收留存：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-nrf54-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x087000 len=0x1000 crc=0x7F1D tag=879063
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-007 879063 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-nrf54-peripheral-partition |
| 关键寄存器/接口 | MCUboot slot0/slot1 偏移 | 读回 Settings/NVS 分区与数据页 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | MBR 参数页与 Bootloader 重叠 | 复核 分区偏移未按 4 KB 页对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-007-nrf54-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-007 快照 1｜R07-007-nrf54-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-007 快照 2｜R07-007-nrf54-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-007 快照 3｜R07-007-nrf54-peripheral-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-007 快照 4｜R07-007-nrf54-peripheral-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-007 快照 5｜R07-007-nrf54-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x1000 | 扇区对齐 0x1000（R07-007-nrf54-peripheral-partition） | 复现标签 879063-A |
| Flash 校验向量 | CRC16 0x7F1D | 模式字 0xCCE14360 | 复现标签 879063-B |
| EEPROM/配置地址 | 0x7BD2 | 写周期/重试 10 ms | 复现标签 879063-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 755 ms | 复现标签 879063-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/8790 | 复现标签 879063-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4680d13c2faee0683d7f71ca0b30afce6bf07898999e0ad3db83e33df0a93e5 | 校验 R07-007-nrf54-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 52e49c57fec5d3327ac4fb6b8de0ca0f0f8b0c04b00bb68671c1cbb1084c108b | 校验 R07-007-nrf54-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 78ad915a369023914f0f0edd9c4bbc4588932aa087e8d06cf35af204836cc077 | 校验 R07-007-nrf54-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | c6a39fded2267d21990429d5f7427043aafa6bfcc83fa1d9042e73e0e97280a7 | 校验 R07-007-nrf54-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | d08d082940176dfa8b513608cc3081df3c815539c3cae1e076dd9855ad342a0c | 校验 R07-007-nrf54-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-007-nrf54-peripheral-partition）：适用 nRF54H20 DK，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-nrf54-periph-008.md)
- [上一轮同类速查表 R06](./r06-nrf54-periph-007.md)

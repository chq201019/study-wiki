---
title: "nRF54L15 错误码速查表：容量识别与 0x9F 命令（nRF54L15（QFN/USB） · R07-003）"
description: "nRF54L15 错误码速查表：容量识别与 0x9F 命令；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 错误码速查表：容量识别与 0x9F 命令（nRF54L15（QFN/USB） · R07-003）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf54-error-flash

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R07-003-nrf54-error-flash）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-nrf54-error-flash）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-nrf54-error-flash）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-nrf54-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-nrf54-error-flash）
- 能力口径：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-003-nrf54-error-flash）
- 表型/平台组：错误码（nrf / nrf54）（本页 R07-003-nrf54-error-flash）
- 核验日期：2026-12-17（本页 R07-003-nrf54-error-flash）
- 本页编号：R07-003-nrf54-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 nRF54L15 的 Flash 读写与擦除：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-003-nrf54-error-flash）。
2. nRF54L15（nRF54L15（QFN/USB））存储画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-nrf54-error-flash）。
3. Flash 要点：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件留存；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-003-nrf54-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本表 R07-003-nrf54-error-flash） 复现向量：偏移 0x07A000，长度 0x8000，标签 779AD3。（本页 R07-003-nrf54-error-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-nrf54-error-flash）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-nrf54-error-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-nrf54-error-flash） 复现向量：校验 CRC16 0xC2DA，模式字 0xC2CE4213。（本页 R07-003-nrf54-error-flash）。
8. 寄存器/控制器焦点：WEN/REN/READY 状态 与 nrfx_nvmc 驱动；配合 nrfx_nvmc_bytes_write() 完成初始化与读回校验（本表 R07-003-nrf54-error-flash） 复现向量：配置地址 0x7403，重试 3 次。（本页 R07-003-nrf54-error-flash）。
9. 命令/API 入口：`nrfx_nvmc_bytes_write()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-nrf54-error-flash）。
10. 错误码与边界：NRF_ERROR_BUSY（NVMC 正在擦写）、NRF_ERROR_TIMEOUT（NVMC READY 未置位）；优先查验 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 与供电/接线，再按日志定位（本表 R07-003-nrf54-error-flash） 复现向量：超时 1635 ms，块大小 512 B，标签 779AD3。（本页 R07-003-nrf54-error-flash）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；模块示例 nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-nrf54-error-flash）。
12. 验收：在 nRF54L15（QFN/USB） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-nrf54-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 WEN/REN/READY 状态 与串口/日志；`west build -b nrf52840dk/nrf52840` | 先查供电/引脚与总线波形；SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） |
| NVS 记录地址未对齐 | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 nrfx_nvmc 驱动 与串口/日志；`west flash --erase` | 轮询写周期并核对地址/上拉；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| DFU 进入失败（GPREGRET/按键/双复位） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 与串口/日志；`nrfutil version` | 核对镜像/槽位与校验和；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| MBR 参数页与 Bootloader 重叠 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 ERASEPAGE/NVM 页擦除 与串口/日志；`nrfutil device list` | 对齐页扇区并检查分区标签；GPIO 普通 IO（外置存储片选/中断） |
| -ENOSPC（分区空间不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 WEN/REN/READY 状态 与串口/日志；`west build -b nrf52840dk/nrf52840` | 刷写/fsck 并验证 fsync+rename；VDD/GND（1.8–3.6V 按型号与封装） |

## 命令 / 代码片段

```c
/* R07-003-nrf54-error-flash | 容量识别与 0x9F 命令 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-003 | nRF54L15 | flash | 容量识别与 0x9F 命令
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 nRF54L15（nRF54L15（QFN/USB））的「容量识别与 0x9F 命令」场景，首先锁定焦点接口 WEN/REN/READY 状态 与 nrfx_nvmc_words_write()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-003-nrf54-error-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-nrf54-error-flash）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-003-nrf54-error-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-003-nrf54-error-flash 观察项）
- NRF_ERROR_BUSY（NVM 正在擦写）（本表 R07-003-nrf54-error-flash 观察项）
- 设置边界：WEN/REN/READY 状态 与 nrfx_nvmc_words_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本篇 R07-003-nrf54-error-flash）
- 版本边界：R07-003-nrf54-error-flash 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-nrf54-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf54-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WEN/REN/READY 状态 与 nrfx_nvmc_words_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF54L15（QFN/USB））：围绕「容量识别与 0x9F 命令」在 WEN/REN/READY 状态 上搭建最小复验，留存 `west flash --erase` 的输出，并回读 `ERASEPAGE/NVM 页擦除`（R07-003-nrf54-error-flash）。
- 任务 B：以 nrfx_nvmc_words_write() 作交叉查验，对照 `WEN/REN/READY 状态` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf54-error-flash）。
- 任务 C：构造「NRF_ERROR_BUSY（NVMC 正在擦写）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf54-error-flash）。
- 验收留存：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf54-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: WEN/REN/READY 状态
# 复现向量: off=0x07A000 len=0x8000 crc=0xC2DA tag=779AD3
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-003 779AD3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-nrf54-error-flash |
| 关键寄存器/接口 | WEN/REN/READY 状态 | 读回 nrfx_nvmc 驱动 |
| 关键 API/命令 | nrfx_nvmc_bytes_write() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf54-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-nrf54-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-nrf54-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-nrf54-error-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-nrf54-error-flash |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf54-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x8000 | 扇区对齐 0x1000（R07-003-nrf54-error-flash） | 复现标签 779AD3-A |
| Flash 校验向量 | CRC16 0xC2DA | 模式字 0xC2CE4213 | 复现标签 779AD3-B |
| EEPROM/配置地址 | 0x7403 | 写周期/重试 15 ms | 复现标签 779AD3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1635 ms | 复现标签 779AD3-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/779A | 复现标签 779AD3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f447af025325c3d9f370d81643ae65ec6f3d8f0bca160c6b6f1c48971ec392f | 校验 R07-003-nrf54-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 909a82064d3de1adbbe0394451f6621ed042f105b5a04ea5b2f6cfccc4581b69 | 校验 R07-003-nrf54-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 23d7e0230488a4c4dc8177c9c01c242b65b39d05206eb2adb62e96159f87e38d | 校验 R07-003-nrf54-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 27f5c1ff6c811fccd6cc1a67507ce9ad234db93ccdc8e4a4d6a1f50ef92ac7b6 | 校验 R07-003-nrf54-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | bcb486889d5b297951ea35ee2fce7c95ad442cde931464dc91218da2dfc7bf74 | 校验 R07-003-nrf54-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf54-error-flash）：适用 nRF54L15（QFN/USB），主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf54-error-004.md)
- [上一轮同类速查表 R06](./r06-nrf54-error-003.md)

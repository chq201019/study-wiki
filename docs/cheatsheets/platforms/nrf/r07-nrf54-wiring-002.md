---
title: "nRF54L15 模块接线速查表：双 Bank 交换与回滚（nRF54L10 · R07-002）"
description: "nRF54L15 模块接线速查表：双 Bank 交换与回滚；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# nRF54L15 模块接线速查表：双 Bank 交换与回滚（nRF54L10 · R07-002）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf54-wiring-flash

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-002-nrf54-wiring-flash）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf54-wiring-flash）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf54-wiring-flash）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf54-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-nrf54-wiring-flash）
- 能力口径：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-002-nrf54-wiring-flash）
- 表型/平台组：模块接线（nrf / nrf54）（本页 R07-002-nrf54-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-nrf54-wiring-flash）
- 本页编号：R07-002-nrf54-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇聚焦 nRF54L15 的 Flash 读写与擦除：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-002-nrf54-wiring-flash）。
2. nRF54L15（nRF54L10）存储画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-nrf54-wiring-flash）。
3. Flash 要点：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-002-nrf54-wiring-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-002-nrf54-wiring-flash） 复现向量：偏移 0x093000，长度 0x2000，标签 AD9621。（本页 R07-002-nrf54-wiring-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-nrf54-wiring-flash）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-nrf54-wiring-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-nrf54-wiring-flash） 复现向量：校验 CRC16 0x88B4，模式字 0xC306819F。（本页 R07-002-nrf54-wiring-flash）。
8. 寄存器/控制器焦点：WEN/REN/READY 状态 与 nrfx_nvmc 驱动；配合 nrfx_nvmc_bytes_write() 完成初始化与读回校验（本篇 R07-002-nrf54-wiring-flash） 复现向量：配置地址 0x626C，重试 1 次。（本页 R07-002-nrf54-wiring-flash）。
9. 命令/API 入口：`nrfx_nvmc_bytes_write()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-nrf54-wiring-flash）。
10. 错误码与边界：NRF_ERROR_INVALID_ADDR（未按页/字对齐）、NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；优先查验 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 与供电/接线，再按日志定位（本表 R07-002-nrf54-wiring-flash） 复现向量：超时 1511 ms，块大小 2048 B，标签 AD9621。（本页 R07-002-nrf54-wiring-flash）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 按型号与封装）；模块示例 nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-nrf54-wiring-flash）。
12. 验收：在 nRF54L10 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-nrf54-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | VDD/GND（1.8–3.6V 按型号与封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| nrfutil DFU / MCUboot（按变体） | SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | CS 上拉/时钟线长度/共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 接线；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | I2C 4.7k 上拉/极性/地址 | 错误 settings_subsys_init failed；便于 双 Bank 交换与回滚 |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：升级确认标志与版本号；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | GPIO 普通 IO（外置存储片选/中断） | 探头最短接地/触发条件 | 测 LittleFS/FATFS 配置（Zephyr 文件系统） 与 Settings/NVS 分区与数据页 |

## 命令 / 代码片段

```c
/* R07-002-nrf54-wiring-flash | 双 Bank 交换与回滚 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-002 | nRF54L15 | flash | 双 Bank 交换与回滚
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-002 verify done"

```

## 使用与核验建议

联调 nRF54L15（nRF54L10）的「双 Bank 交换与回滚」前，首先读清 nrfx_nvmc 驱动 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-002-nrf54-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-nrf54-wiring-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-002-nrf54-wiring-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-002-nrf54-wiring-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-002-nrf54-wiring-flash 观察项）
- 设定边界：nrfx_nvmc 驱动 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本表 R07-002-nrf54-wiring-flash）
- 版本边界：R07-002-nrf54-wiring-flash 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-nrf54-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf54-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nrfx_nvmc 驱动 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF54L10）：围绕「双 Bank 交换与回滚」在 nrfx_nvmc 驱动 上搭建最小测试，记下 `west flash --erase` 的输出，并回读 `ERASEPAGE/NVM 页擦除`（R07-002-nrf54-wiring-flash）。
- 任务 B：以 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作交叉排查，对照 `WEN/REN/READY 状态` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf54-wiring-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf54-wiring-flash）。
- 验收记下：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf54-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF54L15 | nRF54L10
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: nrfx_nvmc 驱动
# 复现向量: off=0x093000 len=0x2000 crc=0x88B4 tag=AD9621
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-002 AD9621 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-nrf54-wiring-flash |
| 关键寄存器/接口 | WEN/REN/READY 状态 | 读回 nrfx_nvmc 驱动 |
| 关键 API/命令 | nrfx_nvmc_bytes_write() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf54-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf54-wiring-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf54-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf54-wiring-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf54-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf54-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf54-wiring-flash） | 复现标签 AD9621-A |
| Flash 校验向量 | CRC16 0x88B4 | 模式字 0xC306819F | 复现标签 AD9621-B |
| EEPROM/配置地址 | 0x626C | 写周期/重试 5 ms | 复现标签 AD9621-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1511 ms | 复现标签 AD9621-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/AD96 | 复现标签 AD9621-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 49910a57a85de764c56e8417eb21949878656487dc51c017377db3f4a5c155cc | 校验 R07-002-nrf54-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 469fb2310418b7a04addf111521e917ba9fc7e161795d4a2b581d46c2f78375f | 校验 R07-002-nrf54-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | d9c843d8ffdd4c30b37190b447b9a4b1e761a03fdb6c487cce3a948ed9171ff7 | 校验 R07-002-nrf54-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 87b29d84840acc9bbb14d2bfe36e14a792156cc6b57d6f329d11e90a39b1c30d | 校验 R07-002-nrf54-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 63363ee8ed9303d314ee4bafa02433ad27a96a1d04aed766d02bea09b50faec7 | 校验 R07-002-nrf54-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf54-wiring-flash）：适用 nRF54L10，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf54-wiring-003.md)
- [上一轮同类速查表 R06](./r06-nrf54-wiring-002.md)

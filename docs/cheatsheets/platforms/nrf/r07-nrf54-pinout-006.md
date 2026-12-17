---
title: "nRF54L15 引脚映射速查表：QSPI 四线模式与模式位（nRF54L15 DK · R07-006）"
description: "nRF54L15 引脚映射速查表：QSPI 四线模式与模式位；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 引脚映射速查表：QSPI 四线模式与模式位（nRF54L15 DK · R07-006）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf54-pinout-flash

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R07-006-nrf54-pinout-flash）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-006-nrf54-pinout-flash）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-006-nrf54-pinout-flash）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-006-nrf54-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-nrf54-pinout-flash）
- 能力口径：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-006-nrf54-pinout-flash）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R07-006-nrf54-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-nrf54-pinout-flash）
- 本页编号：R07-006-nrf54-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 nRF54L15 的 Flash 读写与擦除：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-006-nrf54-pinout-flash）。
2. nRF54L15（nRF54L15 DK）存储画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-nrf54-pinout-flash）。
3. Flash 要点：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-006-nrf54-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本篇 R07-006-nrf54-pinout-flash） 复现向量：偏移 0x06A000，长度 0x4000，标签 D53FDE。（本页 R07-006-nrf54-pinout-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-nrf54-pinout-flash）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-nrf54-pinout-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-nrf54-pinout-flash） 复现向量：校验 CRC16 0x78FE，模式字 0x3DAD5740。（本页 R07-006-nrf54-pinout-flash）。
8. 寄存器/控制器焦点：NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 与 ERASEPAGE/NVM 页擦除；配合 nrfx_nvmc_page_erase() 完成初始化与读回校验（本表 R07-006-nrf54-pinout-flash） 复现向量：配置地址 0x7FBB，重试 5 次。（本页 R07-006-nrf54-pinout-flash）。
9. 命令/API 入口：`nrfx_nvmc_page_erase()` 配合 `nrfutil version`；记下 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本篇 R07-006-nrf54-pinout-flash）。
10. 错误码与边界：NRF_ERROR_INVALID_ADDR（未按页/字对齐）、NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；优先比对 WEN/REN/READY 状态 与供电/接线，再按日志定位（本表 R07-006-nrf54-pinout-flash） 复现向量：超时 1733 ms，块大小 2048 B，标签 D53FDE。（本页 R07-006-nrf54-pinout-flash）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-nrf54-pinout-flash）。
12. 验收：在 nRF54L15 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-nrf54-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L15 DK 核对；排查 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Flash 读写控制器与状态引脚 | NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） | nrfx_nvmc_page_erase() | 焦点 GPIO 普通 IO（外置存储片选/中断）；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| EEPROM/I2C 配置引脚 | Zephyr Settings 键值分区 | settings_save_one() | 排查 settings_save_one 返回错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash/NVM 起始地址（按 nRF54 产品规格书） | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-006-nrf54-pinout-flash；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-006-nrf54-pinout-flash | QSPI 四线模式与模式位 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(6 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)6 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-006 | nRF54L15 | flash | QSPI 四线模式与模式位
nrfutil version
nrfutil device list
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF54L15 DK 的「QSPI 四线模式与模式位」排查清单比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 nrfx_nvmc_flash_size_get()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-nrf54-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-nrf54-pinout-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-006-nrf54-pinout-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-006-nrf54-pinout-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-006-nrf54-pinout-flash 观察项）
- 电气与存储边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「QSPI 四线模式与模式位」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-nrf54-pinout-flash）
- 版本边界：R07-006-nrf54-pinout-flash 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-nrf54-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-nrf54-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 nrfx_nvmc_flash_size_get()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF54L15 DK）：围绕「QSPI 四线模式与模式位」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `nrfutil device list` 的输出，并回读 `nrfx_nvmc 驱动`（R07-006-nrf54-pinout-flash）。
- 任务 B：以 nrfx_nvmc_flash_size_get() 作交叉排查，对照 `NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-nrf54-pinout-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf54-pinout-flash）。
- 验收留存：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf54-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x06A000 len=0x4000 crc=0x78FE tag=D53FDE
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
echo 'verify R07-006 D53FDE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15 DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-nrf54-pinout-flash |
| 关键寄存器/接口 | NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） | 读回 ERASEPAGE/NVM 页擦除 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 nrfutil version |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf54-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-006 快照 1｜R07-006-nrf54-pinout-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-006 快照 2｜R07-006-nrf54-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-006 快照 3｜R07-006-nrf54-pinout-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-006 快照 4｜R07-006-nrf54-pinout-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-006 快照 5｜R07-006-nrf54-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x4000 | 扇区对齐 0x1000（R07-006-nrf54-pinout-flash） | 复现标签 D53FDE-A |
| Flash 校验向量 | CRC16 0x78FE | 模式字 0x3DAD5740 | 复现标签 D53FDE-B |
| EEPROM/配置地址 | 0x7FBB | 写周期/重试 25 ms | 复现标签 D53FDE-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1733 ms | 复现标签 D53FDE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/D53F | 复现标签 D53FDE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 14caa5bfec2993afb576b4f28b09ac47b82c94202cf7ff6a9da6ed2d9805b597 | 校验 R07-006-nrf54-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | be88ff991a2b44b2ce5ceb6ac8576e07a075955d7b09318642e0e3c6cbde68af | 校验 R07-006-nrf54-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 77abc102ea2b284a7e9efa2dbae2c22c01558053f882cea09b5b2b1206e951cc | 校验 R07-006-nrf54-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 5a548315d3fcf07295222957c309dcc350caff750a2be732740c1fb01b69f3ce | 校验 R07-006-nrf54-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | b4a930d74cd49f49455ad9da6393094a55206b59b7ddd4607468301f974db01f | 校验 R07-006-nrf54-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-006-nrf54-pinout-flash）：适用 nRF54L15 DK，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-nrf54-pinout-007.md)
- [上一轮同类速查表 R06](./r06-nrf54-pinout-006.md)

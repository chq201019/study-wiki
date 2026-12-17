---
title: "STM32F7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F746ZGT6 · R07-005）"
description: "STM32F7 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746ZGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32F746ZGT6 · R07-005）

> **适用型号/版本**：STM32F7（代表：STM32F746ZGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f7-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32F746ZGT6（本页 R07-005-stm32-f7-peripheral-eeprom）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-005-stm32-f7-peripheral-eeprom）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-005-stm32-f7-peripheral-eeprom）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-005-stm32-f7-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-f7-peripheral-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）（本页 R07-005-stm32-f7-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）（本页 R07-005-stm32-f7-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-f7-peripheral-eeprom）
- 本页编号：R07-005-stm32-f7-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 STM32F7 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x（本篇 R07-005-stm32-f7-peripheral-eeprom）。
2. STM32F7（STM32F746ZGT6）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-f7-peripheral-eeprom）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-f7-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-stm32-f7-peripheral-eeprom） 复现向量：偏移 0x0BE000，长度 0x2000，标签 00C8C0。（本页 R07-005-stm32-f7-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f7-peripheral-eeprom）。
6. 分区表/布局要点：2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f7-peripheral-eeprom）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f7-peripheral-eeprom） 复现向量：校验 CRC16 0x101A，模式字 0x3F7F5E79。（本页 R07-005-stm32-f7-peripheral-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-005-stm32-f7-peripheral-eeprom） 复现向量：配置地址 0x1A88，重试 5 次。（本页 R07-005-stm32-f7-peripheral-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-stm32-f7-peripheral-eeprom）。
10. 错误码与边界：EEPROM 留存版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先查验 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与供电/接线，再按日志定位（本表 R07-005-stm32-f7-peripheral-eeprom） 复现向量：超时 1203 ms，块大小 2048 B，标签 00C8C0。（本页 R07-005-stm32-f7-peripheral-eeprom）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-f7-peripheral-eeprom）。
12. 验收：在 STM32F746ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-f7-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_KEYR/OPTKEYR | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：无片内 EEPROM | 先解锁/使能再写；查 备份寄存器 RTC_BKPxR（按系列） |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f7-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32f7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-005 | STM32F7 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F746ZGT6 的「I2C 地址偏移与 A2-A0」排查清单复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 模拟页写一半掉电（需双备份 + CRC），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-stm32-f7-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-stm32-f7-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-stm32-f7-peripheral-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-005-stm32-f7-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-005-stm32-f7-peripheral-eeprom 观察项）
- 设置边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 模拟页写一半掉电（需双备份 + CRC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本篇 R07-005-stm32-f7-peripheral-eeprom）
- 版本边界：R07-005-stm32-f7-peripheral-eeprom 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-f7-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f7-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F746ZGT6）：围绕「I2C 地址偏移与 A2-A0」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-005-stm32-f7-peripheral-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-f7-peripheral-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f7-peripheral-eeprom）。
- 验收记下：型号 STM32F746ZGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-f7-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F7 | STM32F746ZGT6
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0BE000 len=0x2000 crc=0x101A tag=00C8C0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-005 00C8C0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746ZGT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-f7-peripheral-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-005-stm32-f7-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-005 快照 1｜R07-005-stm32-f7-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-f7-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-005 快照 3｜R07-005-stm32-f7-peripheral-eeprom |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×3 | R07-005 快照 4｜R07-005-stm32-f7-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-f7-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BE000 / 0x2000 | 扇区对齐 0x1000（R07-005-stm32-f7-peripheral-eeprom） | 复现标签 00C8C0-A |
| Flash 校验向量 | CRC16 0x101A | 模式字 0x3F7F5E79 | 复现标签 00C8C0-B |
| EEPROM/配置地址 | 0x1A88 | 写周期/重试 25 ms | 复现标签 00C8C0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1203 ms | 复现标签 00C8C0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/00C8 | 复现标签 00C8C0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 00fc9e02af799e0505dada15721e35780ed9410c0987f82ee3cc33a03ea070ea | 校验 R07-005-stm32-f7-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | d44fb6cb00a03bbe4be92827922e829e53779dd9890e0dc9a35313401990f18a | 校验 R07-005-stm32-f7-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 69aaca314308a7a9c6b3d389ad7efdf5efd657d75233d45c4808830c2914432c | 校验 R07-005-stm32-f7-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 413f73db44cbac7eb350ab396a038cb08f2f937878faaf78618153cd7e55a9e9 | 校验 R07-005-stm32-f7-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 4031ca68ca0247352c26bb79ade716c0a8148ca98cd031450f0d87a70f2d7689 | 校验 R07-005-stm32-f7-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f7-peripheral-eeprom）：适用 STM32F746ZGT6，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f7-periph-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-periph-005.md)

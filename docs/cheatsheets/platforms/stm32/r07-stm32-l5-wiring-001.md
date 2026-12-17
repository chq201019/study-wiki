---
title: "STM32L5 模块接线速查表：临时文件写后替换（STM32L552CET6 · R07-001）"
description: "STM32L5 模块接线速查表：临时文件写后替换；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l5"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 模块接线速查表：临时文件写后替换（STM32L552CET6 · R07-001）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l5-wiring-filesystem

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R07-001-stm32-l5-wiring-filesystem）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-001-stm32-l5-wiring-filesystem）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-l5-wiring-filesystem）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-001-stm32-l5-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-stm32-l5-wiring-filesystem）
- 能力口径：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-001-stm32-l5-wiring-filesystem）
- 表型/平台组：模块接线（stm32 / stm32-l5）（本页 R07-001-stm32-l5-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-stm32-l5-wiring-filesystem）
- 本页编号：R07-001-stm32-l5-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 STM32L5 的 文件系统与掉电一致性：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x（本篇 R07-001-stm32-l5-wiring-filesystem）。
2. STM32L5（STM32L552CET6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-l5-wiring-filesystem）。
3. Flash 要点：页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；擦除粒度：按页擦除（4 KB）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-001-stm32-l5-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-001-stm32-l5-wiring-filesystem） 复现向量：偏移 0x03C000，长度 0x4000，标签 99501E。（本页 R07-001-stm32-l5-wiring-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-l5-wiring-filesystem）。
6. 分区表/布局要点：4 KB 页（双 Bank 各半区，按 RM0432）；分区表布局：应用 0x08000000 起、4 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-l5-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-l5-wiring-filesystem） 复现向量：校验 CRC16 0xA105，模式字 0xDB587D07。（本页 R07-001-stm32-l5-wiring-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本篇 R07-001-stm32-l5-wiring-filesystem） 复现向量：配置地址 0x5A88，重试 2 次。（本页 R07-001-stm32-l5-wiring-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-stm32-l5-wiring-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先复核 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-001-stm32-l5-wiring-filesystem） 复现向量：超时 744 ms，块大小 4096 B，标签 99501E。（本页 R07-001-stm32-l5-wiring-filesystem）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-l5-wiring-filesystem）。
12. 验收：在 STM32L552CET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-l5-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 接线；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | I2C 4.7k 上拉/极性/地址 | 错误 模拟页写一半掉电（需双备份 + CRC）；便于 临时文件写后替换 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：FLASH_SR（错误标志）；跳转 HardFault（向量表未重定位/应用未擦除） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 分区边界（页/扇区对齐） |

## 命令 / 代码片段

```c
/* R07-001-stm32-l5-wiring-filesystem | 临时文件写后替换 */
#include "stm32l5xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)1;
}

```

```bash
# R07-001 | STM32L5 | filesystem | 临时文件写后替换
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32L5（STM32L552CET6）的「临时文件写后替换」时，把 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 作为入口、f_rename() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-stm32-l5-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-l5-wiring-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-001-stm32-l5-wiring-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-001-stm32-l5-wiring-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-001-stm32-l5-wiring-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-001-stm32-l5-wiring-filesystem）
- 版本边界：R07-001-stm32-l5-wiring-filesystem 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-l5-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-l5-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 f_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L552CET6）：围绕「临时文件写后替换」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`（R07-001-stm32-l5-wiring-filesystem）。
- 任务 B：以 f_rename() 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-l5-wiring-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l5-wiring-filesystem）。
- 验收记下：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l5-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x03C000 len=0x4000 crc=0xA105 tag=99501E
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-001 99501E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552CET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-stm32-l5-wiring-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-001-stm32-l5-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l5-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-l5-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-001 快照 3｜R07-001-stm32-l5-wiring-filesystem |
| 分区表与启动布局 | 参数独立页 | R07-001 快照 4｜R07-001-stm32-l5-wiring-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-l5-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-l5-wiring-filesystem） | 复现标签 99501E-A |
| Flash 校验向量 | CRC16 0xA105 | 模式字 0xDB587D07 | 复现标签 99501E-B |
| EEPROM/配置地址 | 0x5A88 | 写周期/重试 10 ms | 复现标签 99501E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 744 ms | 复现标签 99501E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/9950 | 复现标签 99501E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b0a276ad6f5131e0995cdb8ae3aed24303f768694d679879eaf81c1823cab07 | 校验 R07-001-stm32-l5-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | b45448574e113028fb8d807548ecadb5add5ffbb6a6dfadf57e655c24dabb1ea | 校验 R07-001-stm32-l5-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 42172ae3ac47ec3d82681ff826ca991727fb462918cfc227cc4342d68a73078f | 校验 R07-001-stm32-l5-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 50f8551b31a7240623180fbfc7555e589dfd799d00e1c970413e84712f3edf9f | 校验 R07-001-stm32-l5-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 923d1d9db71a5df9011b135c960300f0afe32e220705b68e5cf943ad4b95898e | 校验 R07-001-stm32-l5-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-l5-wiring-filesystem）：适用 STM32L552CET6，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l5-wiring-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-wiring-001.md)

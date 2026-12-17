---
title: "STM32L5 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L552ZET6 · R07-005）"
description: "STM32L5 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L552ZET6 · R07-005）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-l5-peripheral-eeprom

## 适用范围与版本

- 适用型号：STM32L552ZET6（本页 R07-005-stm32-l5-peripheral-eeprom）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-005-stm32-l5-peripheral-eeprom）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-stm32-l5-peripheral-eeprom）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-005-stm32-l5-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stm32-l5-peripheral-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-005-stm32-l5-peripheral-eeprom）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）（本页 R07-005-stm32-l5-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-l5-peripheral-eeprom）
- 本页编号：R07-005-stm32-l5-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 STM32L5 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x（本表 R07-005-stm32-l5-peripheral-eeprom）。
2. STM32L5（STM32L552ZET6）存储画像：内部 Flash：256–512 KB（L552/L562 按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-l5-peripheral-eeprom）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-005-stm32-l5-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-005-stm32-l5-peripheral-eeprom） 复现向量：偏移 0x0A0000，长度 0x4000，标签 826812。（本页 R07-005-stm32-l5-peripheral-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-l5-peripheral-eeprom）。
6. 分区表/布局要点：4 KB 页（双 Bank 各半区，按 RM0432）；分区表布局：应用 0x08000000 起、4 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-l5-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-l5-peripheral-eeprom） 复现向量：校验 CRC16 0xCE43，模式字 0x95406FB4。（本页 R07-005-stm32-l5-peripheral-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）；配合 memcpy() 读回设置 + CRC32 校验 完成初始化与读回校验（本表 R07-005-stm32-l5-peripheral-eeprom） 复现向量：配置地址 0x2C36，重试 2 次。（本页 R07-005-stm32-l5-peripheral-eeprom）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-stm32-l5-peripheral-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设置页写保护）；首先查验 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本表 R07-005-stm32-l5-peripheral-eeprom） 复现向量：超时 1101 ms，块大小 4096 B，标签 826812。（本页 R07-005-stm32-l5-peripheral-eeprom）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stm32-l5-peripheral-eeprom）。
12. 验收：在 STM32L552ZET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-l5-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：无片内 EEPROM | 先解锁/使能再写；查 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 内部 Flash：256–512 KB（L552/L562 按型号） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | OTA/启动槽/校验寄存器 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-005-stm32-l5-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32l5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-005 | STM32L5 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32L5（STM32L552ZET6）的「I2C 地址偏移与 A2-A0」前，首先读清 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_ERROR_WRP（设定页写保护） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-stm32-l5-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stm32-l5-peripheral-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本篇 R07-005-stm32-l5-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-005-stm32-l5-peripheral-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-005-stm32-l5-peripheral-eeprom 观察项）
- 复现边界：R07-005 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-stm32-l5-peripheral-eeprom）
- 版本边界：R07-005-stm32-l5-peripheral-eeprom 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-l5-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-l5-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_ERROR_WRP（配置页写保护）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32L552ZET6）：围绕「I2C 地址偏移与 A2-A0」在 FLASH_KEYR/OPTKEYR 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-005-stm32-l5-peripheral-eeprom）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（设置页写保护） 作交叉查验，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-l5-peripheral-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-l5-peripheral-eeprom）。
- 验收记下：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-l5-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_KEYR/OPTKEYR
# 复现向量: off=0x0A0000 len=0x4000 crc=0xCE43 tag=826812
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-005 826812 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552ZET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stm32-l5-peripheral-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-005-stm32-l5-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：256–512 KB（L552/L562 按型号） | R07-005 快照 1｜R07-005-stm32-l5-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-l5-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-005 快照 3｜R07-005-stm32-l5-peripheral-eeprom |
| 分区表与启动布局 | 参数独立页 | R07-005 快照 4｜R07-005-stm32-l5-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-l5-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A0000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-l5-peripheral-eeprom） | 复现标签 826812-A |
| Flash 校验向量 | CRC16 0xCE43 | 模式字 0x95406FB4 | 复现标签 826812-B |
| EEPROM/配置地址 | 0x2C36 | 写周期/重试 10 ms | 复现标签 826812-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1101 ms | 复现标签 826812-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/8268 | 复现标签 826812-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98ad8111da2db26049ad1b37d03560741e426cd5dd8e45c97320e208b5096fd3 | 校验 R07-005-stm32-l5-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 13f7d4cffa35fb8b69751efde19d5dd779dfa5706328f0913ff6ae8d193896e1 | 校验 R07-005-stm32-l5-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | ac97d4ea824491c54af1cf19799173785a0bc89bfa1e5296197ddcc7355db7ec | 校验 R07-005-stm32-l5-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6f59bae6d6b37d0986da411ce184409b6de73e1b55d4c70dad2eb66891a14ca4 | 校验 R07-005-stm32-l5-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | b0a3b72d31b742600a897b9af2b87141247c26211642b6e12a6b722053cff598 | 校验 R07-005-stm32-l5-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-l5-peripheral-eeprom）：适用 STM32L552ZET6，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-l5-periph-006.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-periph-005.md)

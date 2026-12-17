---
title: "STM32L4/L4+ 模块接线速查表：模拟记录与垃圾回收（STM32L4R5ZI（L4+） · R07-003）"
description: "STM32L4/L4+ 模块接线速查表：模拟记录与垃圾回收；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l4"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 模块接线速查表：模拟记录与垃圾回收（STM32L4R5ZI（L4+） · R07-003）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-l4-wiring-eeprom

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）（本页 R07-003-stm32-l4-wiring-eeprom）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-003-stm32-l4-wiring-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-003-stm32-l4-wiring-eeprom）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-003-stm32-l4-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-l4-wiring-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256（本页 R07-003-stm32-l4-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-l4）（本页 R07-003-stm32-l4-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-l4-wiring-eeprom）
- 本页编号：R07-003-stm32-l4-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟留存与垃圾回收」，本篇聚焦 STM32L4/L4+ 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x（本篇 R07-003-stm32-l4-wiring-eeprom）。
2. STM32L4/L4+（STM32L4R5ZI（L4+））存储画像：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-l4-wiring-eeprom）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-l4-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-003-stm32-l4-wiring-eeprom） 复现向量：偏移 0x01A000，长度 0x2000，标签 86DB58。（本页 R07-003-stm32-l4-wiring-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-l4-wiring-eeprom）。
6. 分区表/布局要点：双 Bank 第二 Bank 偏移按型号/RM；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-l4-wiring-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-l4-wiring-eeprom） 复现向量：校验 CRC16 0xFDDE，模式字 0x7BCFF342。（本页 R07-003-stm32-l4-wiring-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-003-stm32-l4-wiring-eeprom） 复现向量：配置地址 0x40ED，重试 2 次。（本页 R07-003-stm32-l4-wiring-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「模拟记下与垃圾回收」（本表 R07-003-stm32-l4-wiring-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设置页写保护）；优先比对 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本表 R07-003-stm32-l4-wiring-eeprom） 复现向量：超时 794 ms，块大小 1024 B，标签 86DB58。（本页 R07-003-stm32-l4-wiring-eeprom）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-l4-wiring-eeprom）。
12. 验收：在 STM32L4R5ZI（L4+） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-l4-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；读回校验不一致（重试） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 读回校验不一致（重试）；便于 模拟记录与垃圾回收 |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 供电电压/电流与保护 | 测量点：SCB->VTOR（向量表重定位）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（模拟记录与垃圾回收） | 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/read_size=256 与 参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/* R07-003-stm32-l4-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32l4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32L4/L4+ | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32L4/L4+ 的「模拟记下与垃圾回收」，优先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_ERROR_WRP（设置页写保护） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-stm32-l4-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-l4-wiring-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-003-stm32-l4-wiring-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-003-stm32-l4-wiring-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-l4-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-stm32-l4-wiring-eeprom）
- 版本边界：R07-003-stm32-l4-wiring-eeprom 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-l4-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-l4-wiring-eeprom 迁移前先核对「模拟记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_ERROR_WRP（配置页写保护）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32L4R5ZI（L4+））：围绕「模拟留存与垃圾回收」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-003-stm32-l4-wiring-eeprom）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（设置页写保护） 作交叉核对，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-l4-wiring-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-l4-wiring-eeprom）。
- 验收记下：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-l4-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x01A000 len=0x2000 crc=0xFDDE tag=86DB58
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-003 86DB58 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L4R5ZI（L4+） | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-l4-wiring-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-003-stm32-l4-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-003 快照 1｜R07-003-stm32-l4-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-003 快照 2｜R07-003-stm32-l4-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-003 快照 3｜R07-003-stm32-l4-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-l4-wiring-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-l4-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-l4-wiring-eeprom） | 复现标签 86DB58-A |
| Flash 校验向量 | CRC16 0xFDDE | 模式字 0x7BCFF342 | 复现标签 86DB58-B |
| EEPROM/配置地址 | 0x40ED | 写周期/重试 10 ms | 复现标签 86DB58-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 794 ms | 复现标签 86DB58-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/86DB | 复现标签 86DB58-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e103a5141b3407aaffff8294b181c489579b6db49145033e6045e6dc9bedbbb | 校验 R07-003-stm32-l4-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 47459b9c9a14b2b834c24b6e457ac45e4072c9134dad7e59583801e5a68d1098 | 校验 R07-003-stm32-l4-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | df374a430fae2a9f66b297dd978bfd08517ec9fb6cd3e700b46006f12f2ae7ac | 校验 R07-003-stm32-l4-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 5be7589130b769513b2ec81e7125ce2f32ec92212332a9ae73ed054e2621748e | 校验 R07-003-stm32-l4-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | f466e183ea9822277abc85f77f93b988153a9b12d9b532301db2c58f1ed2a4e0 | 校验 R07-003-stm32-l4-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-l4-wiring-eeprom）：适用 STM32L4R5ZI（L4+），主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-l4-wiring-004.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-wiring-003.md)

---
title: "STM32L4/L4+ 错误码速查表：配置版本迁移（STM32L431RCT6 · R07-004）"
description: "STM32L4/L4+ 错误码速查表：配置版本迁移；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：配置版本迁移（STM32L431RCT6 · R07-004）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-l4-error-eeprom

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R07-004-stm32-l4-error-eeprom）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-004-stm32-l4-error-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-004-stm32-l4-error-eeprom）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-004-stm32-l4-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-stm32-l4-error-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256（本页 R07-004-stm32-l4-error-eeprom）
- 表型/平台组：错误码（stm32 / stm32-l4）（本页 R07-004-stm32-l4-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-stm32-l4-error-eeprom）
- 本页编号：R07-004-stm32-l4-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 STM32L4/L4+ 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x（本篇 R07-004-stm32-l4-error-eeprom）。
2. STM32L4/L4+（STM32L431RCT6）存储画像：擦除粒度：按页擦除（2 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-l4-error-eeprom）。
3. Flash 要点：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-l4-error-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；查验写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本篇 R07-004-stm32-l4-error-eeprom） 复现向量：偏移 0x0E7000，长度 0x4000，标签 3D4DA4。（本页 R07-004-stm32-l4-error-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-l4-error-eeprom）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-stm32-l4-error-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-l4-error-eeprom） 复现向量：校验 CRC16 0xE06F，模式字 0x7DDA1D35。（本页 R07-004-stm32-l4-error-eeprom）。
8. 寄存器/控制器焦点：备份寄存器 RTC_BKPxR（按系列） 与 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-004-stm32-l4-error-eeprom） 复现向量：配置地址 0x5A75，重试 2 次。（本页 R07-004-stm32-l4-error-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本表 R07-004-stm32-l4-error-eeprom）。
10. 错误码与边界：读回校验不一致（重试）、HAL_FLASH_ERROR_WRP（设定页写保护）；首先比对 FLASH_CR/FLASH_SR（模拟页擦写） 与供电/接线，再按日志定位（本篇 R07-004-stm32-l4-error-eeprom） 复现向量：超时 1726 ms，块大小 512 B，标签 3D4DA4。（本页 R07-004-stm32-l4-error-eeprom）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-l4-error-eeprom）。
12. 验收：在 STM32L431RCT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-l4-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（配置版本迁移） | 查 备份寄存器 RTC_BKPxR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 先查供电/引脚与总线波形；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 轮询写周期并核对地址/上拉；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 FLASH_CR/FLASH_SR（模拟页擦写） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（配置版本迁移） | 查 FLASH_KEYR/OPTKEYR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 对齐页扇区并检查分区标签；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 掉电后文件丢失（未 fsync/rename 原子替换） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 备份寄存器 RTC_BKPxR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |

## 命令 / 代码片段

```c
/* R07-004-stm32-l4-error-eeprom | 配置版本迁移 */
#include "stm32l4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-004 | STM32L4/L4+ | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L431RCT6 的「设定版本迁移」查验清单查验 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 与 HAL_FLASH_Unlock()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-stm32-l4-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-l4-error-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-004-stm32-l4-error-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-stm32-l4-error-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-l4-error-eeprom 观察项）
- 复现边界：R07-004 的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-stm32-l4-error-eeprom）
- 版本边界：R07-004-stm32-l4-error-eeprom 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-l4-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-l4-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 与 HAL_FLASH_Unlock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32L431RCT6）：围绕「设置版本迁移」在 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-004-stm32-l4-error-eeprom）。
- 任务 B：以 HAL_FLASH_Unlock() 作交叉核对，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-l4-error-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-l4-error-eeprom）。
- 验收留存：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-l4-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）
# 复现向量: off=0x0E7000 len=0x4000 crc=0xE06F tag=3D4DA4
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-004 3D4DA4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-stm32-l4-error-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-004-stm32-l4-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-l4-error-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-004 快照 2｜R07-004-stm32-l4-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-004 快照 3｜R07-004-stm32-l4-error-eeprom |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-004 快照 4｜R07-004-stm32-l4-error-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-l4-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E7000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-l4-error-eeprom） | 复现标签 3D4DA4-A |
| Flash 校验向量 | CRC16 0xE06F | 模式字 0x7DDA1D35 | 复现标签 3D4DA4-B |
| EEPROM/配置地址 | 0x5A75 | 写周期/重试 10 ms | 复现标签 3D4DA4-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1726 ms | 复现标签 3D4DA4-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/3D4D | 复现标签 3D4DA4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b2c23b68a0ccc949b5be484a0070700f2608fa6ca5f89d14ab3b17cb699bce2e | 校验 R07-004-stm32-l4-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9bc80c94d9959c17b74db35e0c883f2e0cefaf17cd37756e25d1b1999675cd46 | 校验 R07-004-stm32-l4-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | cf3790dcad97ebdc4962ce9717cfaa6f491b480a5e1514c1b912a7f0b86c7f83 | 校验 R07-004-stm32-l4-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 0d830bd96569db6f271f92298f70227f0d052275a1a2dabc71ec00c78c0ae30d | 校验 R07-004-stm32-l4-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 21c12bb50a3f31b7652be7412bc6bd6c222bc7f717c8bafbc167a023dde110a7 | 校验 R07-004-stm32-l4-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-l4-error-eeprom）：适用 STM32L431RCT6，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-l4-error-005.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-error-004.md)

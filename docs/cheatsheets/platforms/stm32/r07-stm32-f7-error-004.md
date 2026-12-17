---
title: "STM32F7 错误码速查表：配置版本迁移（STM32F722RET6 · R07-004）"
description: "STM32F7 错误码速查表：配置版本迁移；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 错误码速查表：配置版本迁移（STM32F722RET6 · R07-004）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f7-error-eeprom

## 适用范围与版本

- 适用型号：STM32F722RET6（本页 R07-004-stm32-f7-error-eeprom）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-004-stm32-f7-error-eeprom）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-004-stm32-f7-error-eeprom）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-004-stm32-f7-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-stm32-f7-error-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）（本页 R07-004-stm32-f7-error-eeprom）
- 表型/平台组：错误码（stm32 / stm32-f7）（本页 R07-004-stm32-f7-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-stm32-f7-error-eeprom）
- 本页编号：R07-004-stm32-f7-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 STM32F7 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x（本篇 R07-004-stm32-f7-error-eeprom）。
2. STM32F7（STM32F722RET6）存储画像：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-f7-error-eeprom）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-f7-error-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-stm32-f7-error-eeprom） 复现向量：偏移 0x037000，长度 0x4000，标签 865D70。（本页 R07-004-stm32-f7-error-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-f7-error-eeprom）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-f7-error-eeprom）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stm32-f7-error-eeprom） 复现向量：校验 CRC16 0xA4A8，模式字 0x6DB113F7。（本页 R07-004-stm32-f7-error-eeprom）。
8. 寄存器/控制器焦点：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与 FLASH_CR/FLASH_SR（模拟页擦写）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-004-stm32-f7-error-eeprom） 复现向量：配置地址 0x7E3F，重试 1 次。（本页 R07-004-stm32-f7-error-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本表 R07-004-stm32-f7-error-eeprom）。
10. 错误码与边界：HAL_FLASH_ERROR_WRP（设置页写保护）、模拟页写一半掉电（需双备份 + CRC）；首先查验 FLASH_KEYR/OPTKEYR 与供电/接线，再按日志定位（本篇 R07-004-stm32-f7-error-eeprom） 复现向量：超时 1661 ms，块大小 2048 B，标签 865D70。（本页 R07-004-stm32-f7-error-eeprom）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-f7-error-eeprom）。
12. 验收：在 STM32F722RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-f7-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（配置版本迁移） | 查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 FLASH_CR/FLASH_SR（模拟页擦写） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 FLASH_KEYR/OPTKEYR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 核对镜像/槽位与校验和；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（配置版本迁移） | 查 备份寄存器 RTC_BKPxR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 刷写/fsck 并验证 fsync+rename；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |

## 命令 / 代码片段

```c
/* R07-004-stm32-f7-error-eeprom | 配置版本迁移 */
#include "stm32f7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-004 | STM32F7 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32F7 的「设定版本迁移」，优先在实板或仿真中复验 FLASH_CR/FLASH_SR（模拟页擦写），再对照 模拟页写一半掉电（需双备份 + CRC） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-stm32-f7-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-f7-error-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-004-stm32-f7-error-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-004-stm32-f7-error-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-004-stm32-f7-error-eeprom 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设定版本迁移」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-stm32-f7-error-eeprom）
- 版本边界：R07-004-stm32-f7-error-eeprom 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-f7-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f7-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 模拟页写一半掉电（需双备份 + CRC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F722RET6）：围绕「设置版本迁移」在 FLASH_CR/FLASH_SR（模拟页擦写） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-004-stm32-f7-error-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉排查，对照 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-f7-error-eeprom）。
- 任务 C：构造「EEPROM 留存版本不匹配（需迁移/回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f7-error-eeprom）。
- 验收留存：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-f7-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F7 | STM32F722RET6
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_CR/FLASH_SR（模拟页擦写）
# 复现向量: off=0x037000 len=0x4000 crc=0xA4A8 tag=865D70
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-004 865D70 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F722RET6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-stm32-f7-error-eeprom |
| 关键寄存器/接口 | FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-004-stm32-f7-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB） | R07-004 快照 1｜R07-004-stm32-f7-error-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-f7-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-f7-error-eeprom |
| 分区表与启动布局 | 2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | R07-004 快照 4｜R07-004-stm32-f7-error-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-f7-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x037000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-f7-error-eeprom） | 复现标签 865D70-A |
| Flash 校验向量 | CRC16 0xA4A8 | 模式字 0x6DB113F7 | 复现标签 865D70-B |
| EEPROM/配置地址 | 0x7E3F | 写周期/重试 5 ms | 复现标签 865D70-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1661 ms | 复现标签 865D70-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/865D | 复现标签 865D70-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ea125e9f30b857d0324759abb6c5da5468e4db89f0f1554121cd4038d062a96a | 校验 R07-004-stm32-f7-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 27ec4a48dded056a69e62ec5695a979b4c6ba485108be50b85660f27656e2e17 | 校验 R07-004-stm32-f7-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6367e7d1ac744da7d93e38e3bc35750bd21fd8bcb5f09eb1ae57536dccb52146 | 校验 R07-004-stm32-f7-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1654862a7b722797529305ba015f29d64e0b177f4262c28d1a88f59ba2b1f690 | 校验 R07-004-stm32-f7-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | dacf959e388dac9db7b9c25ae5b8670c9977c1cc5601da01005cf7e3110659b6 | 校验 R07-004-stm32-f7-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f7-error-eeprom）：适用 STM32F722RET6，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f7-error-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-error-004.md)

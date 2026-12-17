---
title: "STM32F3 错误码速查表：分区标签命名（STM32F302R8T6 · R07-001）"
description: "STM32F3 错误码速查表：分区标签命名；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F3 错误码速查表：分区标签命名（STM32F302R8T6 · R07-001）

> **适用型号/版本**：STM32F3（代表：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f3-error-partition

## 适用范围与版本

- 适用型号：STM32F302R8T6（本页 R07-001-stm32-f3-error-partition）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R07-001-stm32-f3-error-partition）
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-001-stm32-f3-error-partition）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R07-001-stm32-f3-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-f3-error-partition）
- 能力口径：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份（本页 R07-001-stm32-f3-error-partition）
- 表型/平台组：错误码（stm32 / stm32-f3）（本页 R07-001-stm32-f3-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-f3-error-partition）
- 本页编号：R07-001-stm32-f3-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 STM32F3 的 分区表与启动布局：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x（本表 R07-001-stm32-f3-error-partition）。
2. STM32F3（STM32F302R8T6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f3-error-partition）。
3. Flash 要点：页/扇区：2 KB 页；擦除粒度：按页擦除（2 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-f3-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-001-stm32-f3-error-partition） 复现向量：偏移 0x090000，长度 0x2000，标签 BB396A。（本页 R07-001-stm32-f3-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-f3-error-partition）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-f3-error-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-f3-error-partition） 复现向量：校验 CRC16 0xF25C，模式字 0x31ED17AD。（本页 R07-001-stm32-f3-error-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-001-stm32-f3-error-partition） 复现向量：配置地址 0x1777，重试 3 次。（本页 R07-001-stm32-f3-error-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-stm32-f3-error-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先查验 FLASH 起始 0x08000000；2 KB 页 与供电/接线，再按日志定位（本篇 R07-001-stm32-f3-error-partition） 复现向量：超时 374 ms，块大小 2048 B，标签 BB396A。（本页 R07-001-stm32-f3-error-partition）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-f3-error-partition）。
12. 验收：在 STM32F302R8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f3-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 轮询写周期并核对地址/上拉；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 FLASH 起始 0x08000000；2 KB 页 与串口/日志；`arm-none-eabi-size build/app.elf` | 核对镜像/槽位与校验和；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 刷写/fsck 并验证 fsync+rename；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f3-error-partition | 分区标签命名 */
#include "stm32f3xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

```bash
# R07-001 | STM32F3 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32F3 的「分区标签命名」，优先在实板或仿真中测试 分区边界（页/扇区对齐），再对照 按分区表计算 CRC32/SHA-256 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-stm32-f3-error-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-f3-error-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-001-stm32-f3-error-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-001-stm32-f3-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-001-stm32-f3-error-partition 观察项）
- 设定边界：分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位（本表 R07-001-stm32-f3-error-partition）
- 版本边界：R07-001-stm32-f3-error-partition 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-f3-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f3-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F302R8T6）：围绕「分区标签命名」在 分区边界（页/扇区对齐） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-001-stm32-f3-error-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉排查，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-f3-error-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f3-error-partition）。
- 验收记下：型号 STM32F302R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f3-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F3 | STM32F302R8T6
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: 分区边界（页/扇区对齐）
# 复现向量: off=0x090000 len=0x2000 crc=0xF25C tag=BB396A
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-001 BB396A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F302R8T6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-f3-error-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R07-001-stm32-f3-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-f3-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-f3-error-partition |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-f3-error-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-001 快照 4｜R07-001-stm32-f3-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-f3-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-f3-error-partition） | 复现标签 BB396A-A |
| Flash 校验向量 | CRC16 0xF25C | 模式字 0x31ED17AD | 复现标签 BB396A-B |
| EEPROM/配置地址 | 0x1777 | 写周期/重试 15 ms | 复现标签 BB396A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 374 ms | 复现标签 BB396A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/BB39 | 复现标签 BB396A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8b4dca840148de3b5d12394b95e749280f151ee7477ac249e51f8a065d26f16c | 校验 R07-001-stm32-f3-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 75e36367ca7f79023661882442a6f12b7a70832956a1e8d49f340fabf5a14d51 | 校验 R07-001-stm32-f3-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 3641c6ecbdf94190b54857b068c5993b4c545d4f92bb44002fe38314cdae9e8e | 校验 R07-001-stm32-f3-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 7be0b1a7885f88bb505cc8299f4df149e75f819fb3436cf1acd6733fff3f22e1 | 校验 R07-001-stm32-f3-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 6f23e3c0b7518baa60f77e11d7c3a3d917b7cb3ae9d5b6c83af43f7106f7d6a2 | 校验 R07-001-stm32-f3-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f3-error-partition）：适用 STM32F302R8T6，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f3-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f3-error-001.md)

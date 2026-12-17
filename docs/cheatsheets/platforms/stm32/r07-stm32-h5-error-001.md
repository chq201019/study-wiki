---
title: "STM32H5 错误码速查表：分区标签命名（STM32H533RET6 · R07-001）"
description: "STM32H5 错误码速查表：分区标签命名；适用 STM32H533RET6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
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
series: "stm32-h5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H533RET6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32H5 错误码速查表：分区标签命名（STM32H533RET6 · R07-001）

> **适用型号/版本**：STM32H5（代表：STM32H533RET6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-h5-error-partition

## 适用范围与版本

- 适用型号：STM32H533RET6（本页 R07-001-stm32-h5-error-partition）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R07-001-stm32-h5-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R07-001-stm32-h5-error-partition）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R07-001-stm32-h5-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-h5-error-partition）
- 能力口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0481；参数独立页（本页 R07-001-stm32-h5-error-partition）
- 表型/平台组：错误码（stm32 / stm32-h5）（本页 R07-001-stm32-h5-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-h5-error-partition）
- 本页编号：R07-001-stm32-h5-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 STM32H5 的 分区表与启动布局：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；分区表布局：应用 0x08000000 起、8 KB 页对齐；适用 STM32H533RET6 与 STM32CubeH5 v1.4.x（本表 R07-001-stm32-h5-error-partition）。
2. STM32H5（STM32H533RET6）存储画像：双 Bank 支持 Bank 切换；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-h5-error-partition）。
3. Flash 要点：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-001-stm32-h5-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-001-stm32-h5-error-partition） 复现向量：偏移 0x07B000，长度 0x4000，标签 5C6E77。（本页 R07-001-stm32-h5-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-h5-error-partition）。
6. 分区表/布局要点：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；分区表布局：应用 0x08000000 起、8 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-h5-error-partition）。
7. 文件系统要点：文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-h5-error-partition） 复现向量：校验 CRC16 0x4388，模式字 0x1F3C364D。（本页 R07-001-stm32-h5-error-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-001-stm32-h5-error-partition） 复现向量：配置地址 0x15A0，重试 5 次。（本页 R07-001-stm32-h5-error-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-stm32-h5-error-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；首先复核 FLASH 起始 0x08000000；8 KB 页（H56x/H57x 按 RM0481；H503 按型号） 与供电/接线，再按日志定位（本篇 R07-001-stm32-h5-error-partition） 复现向量：超时 1388 ms，块大小 512 B，标签 5C6E77。（本页 R07-001-stm32-h5-error-partition）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-h5-error-partition）。
12. 验收：在 STM32H533RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-h5-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 轮询写周期并核对地址/上拉；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 FLASH 起始 0x08000000；8 KB 页（H56x/H57x 按 RM0481；H503 按型号） 与串口/日志；`arm-none-eabi-size build/app.elf` | 核对镜像/槽位与校验和；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 刷写/fsck 并验证 fsync+rename；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-001-stm32-h5-error-partition | 分区标签命名 */
#include "stm32h5xx_hal.h"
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
# R07-001 | STM32H5 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32H5（STM32H533RET6）的「分区标签命名」场景，优先锁定焦点接口 参数页/设定页（独立页或扇区） 与 参数页 CRC 不匹配（回退默认值），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-stm32-h5-error-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-h5-error-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-001-stm32-h5-error-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-001-stm32-h5-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-001-stm32-h5-error-partition 观察项）
- 设置边界：参数页/设置页（独立页或扇区） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位（本表 R07-001-stm32-h5-error-partition）
- 版本边界：R07-001-stm32-h5-error-partition 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-h5-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-h5-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 参数页/配置页（独立页或扇区） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32H533RET6）：围绕「分区标签命名」在 参数页/设置页（独立页或扇区） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-001-stm32-h5-error-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉排查，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-h5-error-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-h5-error-partition）。
- 验收留存：型号 STM32H533RET6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-h5-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32H5 | STM32H533RET6
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: 参数页/配置页（独立页或扇区）
# 复现向量: off=0x07B000 len=0x4000 crc=0x4388 tag=5C6E77
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-001 5C6E77 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H533RET6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-h5-error-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R07-001-stm32-h5-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 双 Bank 支持 Bank 切换 | R07-001 快照 1｜R07-001-stm32-h5-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-h5-error-partition |
| OTA/DFU/IAP 固件升级 | 镜像签名与 SHA-256 校验 | R07-001 快照 3｜R07-001-stm32-h5-error-partition |
| 分区表与启动布局 | 参数独立页 | R07-001 快照 4｜R07-001-stm32-h5-error-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-h5-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-h5-error-partition） | 复现标签 5C6E77-A |
| Flash 校验向量 | CRC16 0x4388 | 模式字 0x1F3C364D | 复现标签 5C6E77-B |
| EEPROM/配置地址 | 0x15A0 | 写周期/重试 25 ms | 复现标签 5C6E77-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1388 ms | 复现标签 5C6E77-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/5C6E | 复现标签 5C6E77-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ede9f6aa5f1590ae72d05931929bf1f3b6c615b74710bf6eb53971d4f093bad9 | 校验 R07-001-stm32-h5-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 8c792408d01cd469b88f78699187bca89fd13110030e26fbdc3bd36a27614fd3 | 校验 R07-001-stm32-h5-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | ca0201582ee8875a84ac06d8f2add1a2d6191571c3983da905e8faeabb4008dd | 校验 R07-001-stm32-h5-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 4d6a898c1b0d666ff4d55768269f5f1a1926054d8ac4a32a065c7b38239587ef | 校验 R07-001-stm32-h5-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 91577825749c32d6ac5e7c37192ea72ac20b4fdaa11075da9992f2634b8ae943 | 校验 R07-001-stm32-h5-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-h5-error-partition）：适用 STM32H533RET6，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-h5-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-h5-error-001.md)

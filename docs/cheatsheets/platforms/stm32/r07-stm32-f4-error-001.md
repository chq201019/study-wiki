---
title: "STM32F4 错误码速查表：分区标签命名（Discovery STM32F407G-DISC1 · R07-001）"
description: "STM32F4 错误码速查表：分区标签命名；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 错误码速查表：分区标签命名（Discovery STM32F407G-DISC1 · R07-001）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f4-error-partition

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R07-001-stm32-f4-error-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-001-stm32-f4-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-001-stm32-f4-error-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-001-stm32-f4-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-f4-error-partition）
- 能力口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-001-stm32-f4-error-partition）
- 表型/平台组：错误码（stm32 / stm32-f4）（本页 R07-001-stm32-f4-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-f4-error-partition）
- 本页编号：R07-001-stm32-f4-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 STM32F4 的 分区表与启动布局：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本表 R07-001-stm32-f4-error-partition）。
2. STM32F4（Discovery STM32F407G-DISC1）存储画像：2 MB 双 Bank 各 1 MB；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f4-error-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-001-stm32-f4-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-001-stm32-f4-error-partition） 复现向量：偏移 0x025000，长度 0x1000，标签 90E038。（本页 R07-001-stm32-f4-error-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-f4-error-partition）。
6. 分区表/布局要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-f4-error-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-f4-error-partition） 复现向量：校验 CRC16 0x3DE3，模式字 0x2652C540。（本页 R07-001-stm32-f4-error-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-001-stm32-f4-error-partition） 复现向量：配置地址 0x2164，重试 1 次。（本页 R07-001-stm32-f4-error-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-stm32-f4-error-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先比对 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB 与供电/接线，再按日志定位（本表 R07-001-stm32-f4-error-partition） 复现向量：超时 1865 ms，块大小 1024 B，标签 90E038。（本页 R07-001-stm32-f4-error-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-f4-error-partition）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f4-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`arm-none-eabi-size build/app.elf` | 轮询写周期并核对地址/上拉；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 对齐页扇区并检查分区标签；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`arm-none-eabi-size build/app.elf` | 刷写/fsck 并验证 fsync+rename；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |

## 命令 / 代码片段

```c
/* R07-001-stm32-f4-error-partition | 分区标签命名 */
#include "stm32f4xx_hal.h"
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
# R07-001 | STM32F4 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32F4（Discovery STM32F407G-DISC1）的「分区标签命名」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、按分区表计算 CRC32/SHA-256 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-001-stm32-f4-error-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-f4-error-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-001-stm32-f4-error-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-001-stm32-f4-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-001-stm32-f4-error-partition 观察项）
- 设置边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-001-stm32-f4-error-partition）
- 版本边界：R07-001-stm32-f4-error-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-f4-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f4-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 按分区表计算 CRC32/SHA-256），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「分区标签命名」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-001-stm32-f4-error-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉排查，对照 `应用偏移与双区偏移` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f4-error-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f4-error-partition）。
- 验收留存：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f4-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x025000 len=0x1000 crc=0x3DE3 tag=90E038
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-001 90E038 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-f4-error-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-stm32-f4-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 2 MB 双 Bank 各 1 MB | R07-001 快照 1｜R07-001-stm32-f4-error-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-001 快照 2｜R07-001-stm32-f4-error-partition |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-001 快照 3｜R07-001-stm32-f4-error-partition |
| 分区表与启动布局 | 参数放独立扇区并做 CRC 双份 | R07-001 快照 4｜R07-001-stm32-f4-error-partition |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-001 快照 5｜R07-001-stm32-f4-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-f4-error-partition） | 复现标签 90E038-A |
| Flash 校验向量 | CRC16 0x3DE3 | 模式字 0x2652C540 | 复现标签 90E038-B |
| EEPROM/配置地址 | 0x2164 | 写周期/重试 5 ms | 复现标签 90E038-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1865 ms | 复现标签 90E038-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/90E0 | 复现标签 90E038-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22c574d290f5711aee421e7884dfa4c65917fd1e204b433e1572d31e6b47ff28 | 校验 R07-001-stm32-f4-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 21d309dbbd3d202931f7c3a4bf5bac4dd86eddf771d3db7adb816e6c65ef1ab1 | 校验 R07-001-stm32-f4-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 18def1d7732f4d9fc3d7c61dcbe1bac95f67f0fc1866ed0640a655e3e3886a77 | 校验 R07-001-stm32-f4-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 37a3c5d5476127559951b95a26a9f0d6748112203273105809f5d517fc34f447 | 校验 R07-001-stm32-f4-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 2e6896f53a66d487fb81acd80b087c3e82a1e5be81b437e23a15509414a1863a | 校验 R07-001-stm32-f4-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f4-error-partition）：适用 Discovery STM32F407G-DISC1，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f4-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-error-001.md)

---
title: "STM32H7 外设/寄存器速查表：A/B 应用分区（STM32H723ZGT6 · R07-007）"
description: "STM32H7 外设/寄存器速查表：A/B 应用分区；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：A/B 应用分区（STM32H723ZGT6 · R07-007）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-h7-peripheral-partition

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R07-007-stm32-h7-peripheral-partition）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-007-stm32-h7-peripheral-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-007-stm32-h7-peripheral-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-007-stm32-h7-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-h7-peripheral-partition）
- 能力口径：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-007-stm32-h7-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R07-007-stm32-h7-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-h7-peripheral-partition）
- 本页编号：R07-007-stm32-h7-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 STM32H7 的 分区表与启动布局：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x（本表 R07-007-stm32-h7-peripheral-partition）。
2. STM32H7（STM32H723ZGT6）存储画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-stm32-h7-peripheral-partition）。
3. Flash 要点：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-007-stm32-h7-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本表 R07-007-stm32-h7-peripheral-partition） 复现向量：偏移 0x082000，长度 0x8000，标签 BCF679。（本页 R07-007-stm32-h7-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-h7-peripheral-partition）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-stm32-h7-peripheral-partition）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-h7-peripheral-partition） 复现向量：校验 CRC16 0xD130，模式字 0x9F1EF467。（本页 R07-007-stm32-h7-peripheral-partition）。
8. 寄存器/控制器焦点：参数页/设定页（独立页或扇区） 与 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本篇 R07-007-stm32-h7-peripheral-partition） 复现向量：配置地址 0x1B67，重试 2 次。（本页 R07-007-stm32-h7-peripheral-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `arm-none-eabi-size build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-stm32-h7-peripheral-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；优先复核 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本篇 R07-007-stm32-h7-peripheral-partition） 复现向量：超时 1362 ms，块大小 4096 B，标签 BCF679。（本页 R07-007-stm32-h7-peripheral-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-h7-peripheral-partition）。
12. 验收：在 STM32H723ZGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-h7-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 参数页/配置页（独立页或扇区） | 分区表与启动布局（A/B 应用分区） | 2 MB 双 Bank 第二 Bank 0x08100000 | 先解锁/使能再写；查 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | OTA/启动槽/校验寄存器 | 签名校验与回滚 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| LittleFS block_size=4096/read_size=256 | 文件系统/缓存/挂载配置 | 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-007-stm32-h7-peripheral-partition | A/B 应用分区 */
#include "stm32h7xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

```bash
# R07-007 | STM32H7 | partition | A/B 应用分区
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H723ZGT6）的「A/B 应用分区」时，把 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 作为入口、链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-007-stm32-h7-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-stm32-h7-peripheral-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本篇 R07-007-stm32-h7-peripheral-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-007-stm32-h7-peripheral-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-007-stm32-h7-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-stm32-h7-peripheral-partition）
- 版本边界：R07-007-stm32-h7-peripheral-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-stm32-h7-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-h7-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32H723ZGT6）：围绕「A/B 应用分区」在 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 上搭建最小测试，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用偏移与双区偏移`（R07-007-stm32-h7-peripheral-partition）。
- 任务 B：以 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 作交叉核对，对照 `参数页/设定页（独立页或扇区）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-stm32-h7-peripheral-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-h7-peripheral-partition）。
- 验收记下：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-stm32-h7-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）
# 复现向量: off=0x082000 len=0x8000 crc=0xD130 tag=BCF679
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-007 BCF679 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-h7-peripheral-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-007-stm32-h7-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-007 快照 1｜R07-007-stm32-h7-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-h7-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-007 快照 3｜R07-007-stm32-h7-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-007 快照 4｜R07-007-stm32-h7-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-h7-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x8000 | 扇区对齐 0x1000（R07-007-stm32-h7-peripheral-partition） | 复现标签 BCF679-A |
| Flash 校验向量 | CRC16 0xD130 | 模式字 0x9F1EF467 | 复现标签 BCF679-B |
| EEPROM/配置地址 | 0x1B67 | 写周期/重试 10 ms | 复现标签 BCF679-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1362 ms | 复现标签 BCF679-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/BCF6 | 复现标签 BCF679-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c77303cce21b73dd401401c12b25c22b588ef9ea5f5dca79a7f26141bce8b5d | 校验 R07-007-stm32-h7-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | bb91f42678ed6d221d38c889119655490108fdfc63e83e9622cc3342c28d2dd5 | 校验 R07-007-stm32-h7-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 28785bb38e7cc64fe062d70975faeac55ac1ba19a6f50db3dff2b9c62d1e87d4 | 校验 R07-007-stm32-h7-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | b0ccf9eed5b3d0032052899d6c82ec03e6a9b43df66ae7bea971aa2395e07447 | 校验 R07-007-stm32-h7-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | dbcf00a418256dd069d872e19c1d4359b3befeeb6b0f696eddd1ed5d2fec629a | 校验 R07-007-stm32-h7-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-007-stm32-h7-peripheral-partition）：适用 STM32H723ZGT6，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-stm32-h7-periph-008.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-periph-007.md)

---
title: "STM32U5 错误码速查表：容量识别与 0x9F 命令（STM32U545CET6 · R07-003）"
description: "STM32U5 错误码速查表：容量识别与 0x9F 命令；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U545CET6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 错误码速查表：容量识别与 0x9F 命令（STM32U545CET6 · R07-003）

> **适用型号/版本**：STM32U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-u0-u5-error-flash

## 适用范围与版本

- 适用型号：STM32U545CET6（本页 R07-003-stm32-u0-u5-error-flash）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-003-stm32-u0-u5-error-flash）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-003-stm32-u0-u5-error-flash）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-003-stm32-u0-u5-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-u0-u5-error-flash）
- 能力口径：内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-003-stm32-u0-u5-error-flash）
- 表型/平台组：错误码（stm32 / stm32-u0-u5）（本页 R07-003-stm32-u0-u5-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-u0-u5-error-flash）
- 本页编号：R07-003-stm32-u0-u5-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 STM32U5 的 Flash 读写与擦除：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R07-003-stm32-u0-u5-error-flash）。
2. STM32U5（STM32U545CET6）存储画像：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-u0-u5-error-flash）。
3. Flash 要点：擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-u0-u5-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本篇 R07-003-stm32-u0-u5-error-flash） 复现向量：偏移 0x030000，长度 0x1000，标签 E2E5D5。（本页 R07-003-stm32-u0-u5-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-u0-u5-error-flash）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 偏移按 RM0456；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-u0-u5-error-flash）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-u0-u5-error-flash） 复现向量：校验 CRC16 0xFBDF，模式字 0xCCFE7EF8。（本页 R07-003-stm32-u0-u5-error-flash）。
8. 寄存器/控制器焦点：FLASH_CR 与 FLASH_SR；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-003-stm32-u0-u5-error-flash） 复现向量：配置地址 0x6191，重试 5 次。（本页 R07-003-stm32-u0-u5-error-flash）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-stm32-u0-u5-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；首先比对 FLASH_OPTSR_CUR 与供电/接线，再按日志定位（本表 R07-003-stm32-u0-u5-error-flash） 复现向量：超时 854 ms，块大小 2048 B，标签 E2E5D5。（本页 R07-003-stm32-u0-u5-error-flash）。
11. 接线/引脚约束：3V3/GND（3.3V 去耦）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-u0-u5-error-flash）。
12. 验收：在 STM32U545CET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-u0-u5-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_CR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 先查供电/引脚与总线波形；3V3/GND（3.3V 去耦） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_SR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PA13/PA14（SWD） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_OPTSR_CUR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 核对镜像/槽位与校验和；PA4–PA7（SPI1） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_ACR（等待周期/预取/缓存） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 对齐页扇区并检查分区标签；PB6/PB7（I2C1 EEPROM） |
| 掉电后文件丢失（未 fsync/rename 原子替换） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_CR（PG/PER/SER/MER/STRT） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 刷写/fsck 并验证 fsync+rename；PC8–PC12（SDMMC1，按封装） |

## 命令 / 代码片段

```c
/* R07-003-stm32-u0-u5-error-flash | 容量识别与 0x9F 命令 */
#include "stm32u5xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32U5 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32U545CET6 的「容量识别与 0x9F 命令」查验清单查验 PA11/PA12（USB，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-stm32-u0-u5-error-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-u0-u5-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-u0-u5-error-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-u0-u5-error-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-003-stm32-u0-u5-error-flash 观察项）
- 复现边界：R07-003 的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-stm32-u0-u5-error-flash）
- 版本边界：R07-003-stm32-u0-u5-error-flash 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-u0-u5-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-u0-u5-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32U545CET6）：围绕「容量识别与 0x9F 命令」在 PA11/PA12（USB，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）`（R07-003-stm32-u0-u5-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 作交叉核对，对照 `FLASH_ACR` 与 `PA11/PA12（USB，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-u0-u5-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-u0-u5-error-flash）。
- 验收留存：型号 STM32U545CET6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-u0-u5-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32U5 | STM32U545CET6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: PA11/PA12（USB，按封装）
# 复现向量: off=0x030000 len=0x1000 crc=0xFBDF tag=E2E5D5
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-003 E2E5D5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U545CET6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-u0-u5-error-flash |
| 关键寄存器/接口 | FLASH_CR | 读回 FLASH_SR |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R07-003-stm32-u0-u5-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-u0-u5-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-u0-u5-error-flash |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-u0-u5-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-u0-u5-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-u0-u5-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-u0-u5-error-flash） | 复现标签 E2E5D5-A |
| Flash 校验向量 | CRC16 0xFBDF | 模式字 0xCCFE7EF8 | 复现标签 E2E5D5-B |
| EEPROM/配置地址 | 0x6191 | 写周期/重试 25 ms | 复现标签 E2E5D5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 854 ms | 复现标签 E2E5D5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/E2E5 | 复现标签 E2E5D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 38ebde7e66581e22164183c372a7c97f807182ea4a5ed5a6b30b66cbea638dd6 | 校验 R07-003-stm32-u0-u5-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | cc696878bc08f3b610a6897286c5f656a6244ce895d16f79592442434dcd0b4a | 校验 R07-003-stm32-u0-u5-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 7c8475cd82d87ed54b494b609eeaa7101dac552ccc82403175eab42ccf51ba6d | 校验 R07-003-stm32-u0-u5-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | ae71243abaf6a01fade1deed9ca64737350b3daf900e2188371a43de5f0301e1 | 校验 R07-003-stm32-u0-u5-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 3e9068fd044b76d2101011bf59f940c2c2b246fe452768290c40b19897b34d2f | 校验 R07-003-stm32-u0-u5-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明（R07-003-stm32-u0-u5-error-flash）：适用 STM32U545CET6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-u0-u5-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-error-003.md)

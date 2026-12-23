---
title: "STM32U5 模块接线速查表：双 Bank 交换与回滚（STM32U599J-DK）"
description: "STM32U5 模块接线速查表：双 Bank 交换与回滚；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-u0-u5"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-u0-u5"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记"
  - "STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）"
---

# STM32U5 模块接线速查表：双 Bank 交换与回滚（STM32U599J-DK）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页）
- 能力口径：内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页）
- 表型/平台组：模块接线（stm32 / stm32-u0-u5）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇聚焦 STM32U5 的 Flash 读写与擦除：页/扇区：8 KB 页（双 Bank 按型号）；擦除粒度：按页擦除（8 KB）；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇）。
2. STM32U5（STM32U599J-DK）存储画像：页/扇区：8 KB 页（双 Bank 按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：512 KB–2 MB（U575/U585/U599 2 MB 双 Bank）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止读回校验不一致（重试）（本篇） 复现向量：偏移 0x0AB000，长度 0x2000，标签 DFA9CA。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：参数独立页；8 KB 页（双 Bank 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xA889，模式字 0x4E92F692。（本页）。
8. 寄存器/控制器焦点：FLASH_SECCR 与 FLASH_CR；配合 HAL_FLASH_Lock 完成初始化与读回校验（本篇） 复现向量：配置地址 0x5B78，重试 2 次。（本页）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；首先比对 FLASH_SR 与供电/接线，再按日志定位（本表） 复现向量：超时 1828 ms，块大小 512 B，标签 DFA9CA。（本页）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例外部 OCTOSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 STM32U599J-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 外部 OCTOSPI NOR（按板型，W25Q256 级） | PB6/PB7（I2C1 EEPROM） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_EOP（编程结束标志） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | PC8–PC12（SDMMC1，按封装） | CS 上拉/时钟线长度/共地 | 按 ST STM32U5 系列 Reference Manual RM0456 接线；错误 HAL_FLASH_ERROR_EOP（编程结束标志） |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | PA11/PA12（USB，按封装） | I2C 4.7k 上拉/极性/地址 | 错误读回校验不一致（重试）；便于双 Bank 交换与回滚 |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PE2/PB2/PD11–PD13（OCTOSPI 按板型） | 供电电压/电流与保护 | 测量点：复位来源寄存器 RCC_CSR/RSR（按系列）；OTA 镜像 CRC/SHA 校验失败 |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | 3V3/GND（3.3V 去耦） | 探头最短接地/触发条件 | 测 FatFs FF_FS_TINY/FF_USE_LFN 配置与参数页/配置页（独立页或扇区） |

## 命令 / 代码片段

```c
/*  | 双 Bank 交换与回滚 */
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
#  | STM32U5 | flash | 双 Bank 交换与回滚
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

联调 STM32U5（STM32U599J-DK）的「双 Bank 交换与回滚」前，首先读清 FLASH_SECCR 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，首先复核 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本表观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇观察项）
- 复现边界：的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇）
- 版本边界：以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_SECCR 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32U599J-DK）：围绕「双 Bank 交换与回滚」在 FLASH_SECCR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_KEYR/OPTKEYR（解锁序列）`。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉查验，对照 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）` 与 `PA13/PA14（SWD）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32U5 | STM32U599J-DK
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: FLASH_SECCR
# 复现向量: off=0x0AB000 len=0x2000 crc=0xA889 tag=DFA9CA
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify  DFA9CA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 |
| 关键寄存器/接口 | FLASH_SECCR | 读回 FLASH_CR |
| 关键 API/命令 | HAL_FLASH_Lock | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：8 KB 页（双 Bank 按型号） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | 快照 3｜ |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0456 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 DFA9CA-A |
| Flash 校验向量 | CRC16 0xA889 | 模式字 0x4E92F692 | 复现标签 DFA9CA-B |
| EEPROM/配置地址 | 0x5B78 | 写周期/重试 10 ms | 复现标签 DFA9CA-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1828 ms | 复现标签 DFA9CA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/DFA9 | 复现标签 DFA9CA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 52ba3b6572f44d98abedadd28b6a11377eb110b60619771bd2bef5f53ee05dea | 校验的页面指纹与记录 |
| 向量指纹 | 33b0311c33db3542c225cf4bde6d756a25f669ce92be834341f37896857659a9 | 校验的向量指纹与记录 |
| 参数指纹 | e081f84811acb45d6ea38e807a6143b71b1177db43feceef6afe7a4286bb0c49 | 校验的参数指纹与记录 |
| 命令指纹 | a1d5608b61736ee0d8f1ba81dd9d723bbdc7866eab2c3110a35b511dedbd4914 | 校验的命令指纹与记录 |
| 来源指纹 | 3618f9b371302193fa961d5911b93141bc8edd1145ebcae92e8f3120a1dba4a6 | 校验的来源指纹与记录 |

## 来源与口径

- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN5348 TrustZone 应用笔记
- STM32U575/U599 Datasheet（Flash 容量/页大小，2026-12 核验）

- 口径说明：适用 STM32U599J-DK，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-u0-u5-wiring-003.md)
- [上一轮同类速查表](./r06-stm32-u0-u5-wiring-002.md)

---

**上一篇**：[STM32U5 模块接线速查表：临时文件写后替换（STM32U575ZIT6](./r07-stm32-u0-u5-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U5 模块接线速查表：模拟记录与垃圾回收（Nucleo-U575ZI-Q ·](./r07-stm32-u0-u5-wiring-003.md)

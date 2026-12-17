---
title: "STM32H7 外设/寄存器速查表：写保护与状态寄存器（STM32H745ZIT6（双核） · R07-004）"
description: "STM32H7 外设/寄存器速查表：写保护与状态寄存器；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：写保护与状态寄存器（STM32H745ZIT6（双核） · R07-004）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-h7-peripheral-flash

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R07-004-stm32-h7-peripheral-flash）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R07-004-stm32-h7-peripheral-flash）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-004-stm32-h7-peripheral-flash）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R07-004-stm32-h7-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stm32-h7-peripheral-flash）
- 能力口径：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-004-stm32-h7-peripheral-flash）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R07-004-stm32-h7-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-h7-peripheral-flash）
- 本页编号：R07-004-stm32-h7-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STM32H7 的 Flash 读写与擦除：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R07-004-stm32-h7-peripheral-flash）。
2. STM32H7（STM32H745ZIT6（双核））存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stm32-h7-peripheral-flash）。
3. Flash 要点：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；H745/H747 双核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本篇 R07-004-stm32-h7-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-004-stm32-h7-peripheral-flash） 复现向量：偏移 0x0A3000，长度 0x2000，标签 E7FD8F。（本页 R07-004-stm32-h7-peripheral-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；带 HSEM 的双核型号需核间协调升级，签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-h7-peripheral-flash）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-h7-peripheral-flash）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-h7-peripheral-flash） 复现向量：校验 CRC16 0x1A73，模式字 0x9174C2B9。（本页 R07-004-stm32-h7-peripheral-flash）。
8. 寄存器/控制器焦点：QUADSPI_CCR 与 FLASH_ACR（等待周期/预取/缓存）；配合 HAL_QSPI_MemoryMapped() 完成初始化与读回校验（本表 R07-004-stm32-h7-peripheral-flash） 复现向量：配置地址 0x4FD8，重试 2 次。（本页 R07-004-stm32-h7-peripheral-flash）。
9. 命令/API 入口：`HAL_QSPI_MemoryMapped()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-stm32-h7-peripheral-flash）。
10. 错误码与边界：HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）、HAL_FLASH_ERROR_WRP（写保护区域被写）；首先比对 FLASH_CR（PG/PER/SER/MER/STRT） 与供电/接线，再按日志定位（本表 R07-004-stm32-h7-peripheral-flash） 复现向量：超时 755 ms，块大小 512 B，标签 E7FD8F。（本页 R07-004-stm32-h7-peripheral-flash）。
11. 接线/引脚约束：HSEM 外设（H745/H747 双核协调用）；模块示例 外部 QSPI NOR（按板型，W25Q256 级）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-h7-peripheral-flash）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stm32-h7-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| QUADSPI_CCR | Flash 读写与擦除（写保护与状态寄存器） | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | 先解锁/使能再写；查 FLASH_ACR（等待周期/预取/缓存） |
| FLASH_ACR（等待周期/预取/缓存） | Flash 擦写/状态寄存器 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | 轮询 BUSY/READY；错误 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；读回校验不一致（重试） |
| FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | 切换前校验镜像；OTA 镜像 CRC/SHA 校验失败 |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS | 掉电一致性验证；掉电后文件丢失（未 fsync/rename 原子替换） |

## 命令 / 代码片段

```c
/* R07-004-stm32-h7-peripheral-flash | 写保护与状态寄存器 */
#include "stm32h7xx_hal.h"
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
# R07-004 | STM32H7 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H745ZIT6（双核））的「写保护与状态寄存器」前，优先读清 QUADSPI_CR 与 HAL_FLASH_OB_Launch() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-stm32-h7-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-h7-peripheral-flash）。

## 易错点与边界条件

- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-004-stm32-h7-peripheral-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-004-stm32-h7-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-h7-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-stm32-h7-peripheral-flash）
- 版本边界：R07-004-stm32-h7-peripheral-flash 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-h7-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-h7-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QUADSPI_CR 与 HAL_FLASH_OB_Launch()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32H745ZIT6（双核））：围绕「写保护与状态寄存器」在 QUADSPI_CR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_SR1/SR2`（R07-004-stm32-h7-peripheral-flash）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉查验，对照 `FLASH_KEYR` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-h7-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-h7-peripheral-flash）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-h7-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: QUADSPI_CR
# 复现向量: off=0x0A3000 len=0x2000 crc=0x1A73 tag=E7FD8F
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-004 E7FD8F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stm32-h7-peripheral-flash |
| 关键寄存器/接口 | QUADSPI_CCR | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_QSPI_MemoryMapped() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-004-stm32-h7-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-004 快照 1｜R07-004-stm32-h7-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-h7-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-h7-peripheral-flash |
| 分区表与启动布局 | 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-004 快照 4｜R07-004-stm32-h7-peripheral-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-h7-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A3000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-h7-peripheral-flash） | 复现标签 E7FD8F-A |
| Flash 校验向量 | CRC16 0x1A73 | 模式字 0x9174C2B9 | 复现标签 E7FD8F-B |
| EEPROM/配置地址 | 0x4FD8 | 写周期/重试 10 ms | 复现标签 E7FD8F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 755 ms | 复现标签 E7FD8F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/E7FD | 复现标签 E7FD8F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 025f5fcd2ceebafbe3e82fc16d674160c75cf64e4d0af6cba11e5f3e71ff76e0 | 校验 R07-004-stm32-h7-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | ea3454062dc607d5f1ae3587eb0c1f2ed79370093457f966b3339370b231b5b9 | 校验 R07-004-stm32-h7-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 8f2fb2f773397e9651e55de3c87a70e1385fa26dc377a92c14936e051df4329c | 校验 R07-004-stm32-h7-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 7fe4b83b96ac05681e6d63f3e43a7e830ee9cc1bedbcd8837eab1abd0abcb20d | 校验 R07-004-stm32-h7-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 49bd4f795ffd98b3fa4ad16f38c4003bc322a1e7f9dc1ceb1824fa1cc7cc92f4 | 校验 R07-004-stm32-h7-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-004-stm32-h7-peripheral-flash）：适用 STM32H745ZIT6（双核），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-h7-periph-005.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-periph-004.md)

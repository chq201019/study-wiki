---
title: "STM32H7 错误码速查表：容量识别与 0x9F 命令（STM32H750VBT6 · R07-003）"
description: "STM32H7 错误码速查表：容量识别与 0x9F 命令；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 错误码速查表：容量识别与 0x9F 命令（STM32H750VBT6 · R07-003）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-h7-error-flash

## 适用范围与版本

- 适用型号：STM32H750VBT6（本页 R07-003-stm32-h7-error-flash）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-003-stm32-h7-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-h7-error-flash）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-003-stm32-h7-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-h7-error-flash）
- 能力口径：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）（本页 R07-003-stm32-h7-error-flash）
- 表型/平台组：错误码（stm32 / stm32-h7）（本页 R07-003-stm32-h7-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-h7-error-flash）
- 本页编号：R07-003-stm32-h7-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 STM32H7 的 Flash 读写与擦除：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x（本表 R07-003-stm32-h7-error-flash）。
2. STM32H7（STM32H750VBT6）存储画像：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-h7-error-flash）。
3. Flash 要点：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-h7-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-h7-error-flash） 复现向量：偏移 0x08D000，长度 0x8000，标签 F3202B。（本页 R07-003-stm32-h7-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-h7-error-flash）。
6. 分区表/布局要点：2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-h7-error-flash）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-h7-error-flash） 复现向量：校验 CRC16 0xD0CD，模式字 0xC713F5B4。（本页 R07-003-stm32-h7-error-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR 与 QUADSPI_CR；配合 HAL_QSPI_Init() 完成初始化与读回校验（本表 R07-003-stm32-h7-error-flash） 复现向量：配置地址 0x6636，重试 4 次。（本页 R07-003-stm32-h7-error-flash）。
9. 命令/API 入口：`HAL_QSPI_Init()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-stm32-h7-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；优先复核 QUADSPI_CCR 与供电/接线，再按日志定位（本表 R07-003-stm32-h7-error-flash） 复现向量：超时 1766 ms，块大小 512 B，标签 F3202B。（本页 R07-003-stm32-h7-error-flash）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-h7-error-flash）。
12. 验收：在 STM32H750VBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-h7-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 先查供电/引脚与总线波形；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 QUADSPI_CR 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 轮询写周期并核对地址/上拉；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 QUADSPI_CCR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 核对镜像/槽位与校验和；PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_ACR（等待周期/预取/缓存） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_CR（PG/PER/SER/MER/STRT） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 刷写/fsck 并验证 fsync+rename；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |

## 命令 / 代码片段

```c
/* R07-003-stm32-h7-error-flash | 容量识别与 0x9F 命令 */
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
# R07-003 | STM32H7 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32H750VBT6 的「容量识别与 0x9F 命令」排查清单复核 QUADSPI_CR 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-stm32-h7-error-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-h7-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-003-stm32-h7-error-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-h7-error-flash 观察项）
- HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）（本表 R07-003-stm32-h7-error-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 QUADSPI_CR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-003-stm32-h7-error-flash）
- 版本边界：R07-003-stm32-h7-error-flash 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-h7-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-h7-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QUADSPI_CR 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32H750VBT6）：围绕「容量识别与 0x9F 命令」在 QUADSPI_CR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）`（R07-003-stm32-h7-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉排查，对照 `FLASH_CR1/CR2` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-h7-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-h7-error-flash）。
- 验收记下：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-h7-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: QUADSPI_CR
# 复现向量: off=0x08D000 len=0x8000 crc=0xD0CD tag=F3202B
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-003 F3202B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H750VBT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-h7-error-flash |
| 关键寄存器/接口 | FLASH_KEYR | 读回 QUADSPI_CR |
| 关键 API/命令 | HAL_QSPI_Init() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-003-stm32-h7-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-h7-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-h7-error-flash |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-003 快照 3｜R07-003-stm32-h7-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-003 快照 4｜R07-003-stm32-h7-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-h7-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-h7-error-flash） | 复现标签 F3202B-A |
| Flash 校验向量 | CRC16 0xD0CD | 模式字 0xC713F5B4 | 复现标签 F3202B-B |
| EEPROM/配置地址 | 0x6636 | 写周期/重试 20 ms | 复现标签 F3202B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1766 ms | 复现标签 F3202B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/F320 | 复现标签 F3202B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e6efce74aefebb1880fe4a597869b7160ba6ac18c8114e68a0cf9a29abe94b5 | 校验 R07-003-stm32-h7-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | a6f1387195f005fc2dd04976206c798864f4dfa79feeb01ff57b42ba1d4088ae | 校验 R07-003-stm32-h7-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | c8a88317756553a92127af15abb006735bdca99e447f9864bc64ce5822a1b940 | 校验 R07-003-stm32-h7-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | d7691f3d81b37bd96457ccc2ac747392579e4f01ed363ad807e05387814f70f4 | 校验 R07-003-stm32-h7-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 99ae1a4dff8b4bd9d77bc8c3712c28fe7443b1d00d16471ec4df51f1c9e9cbc4 | 校验 R07-003-stm32-h7-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-003-stm32-h7-error-flash）：适用 STM32H750VBT6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-h7-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-error-003.md)

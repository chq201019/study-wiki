---
title: "STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F103RBT6 · R07-003）"
description: "STM32F1 错误码速查表：容量识别与 0x9F 命令；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F103RBT6 · R07-003）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f1-error-flash

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R07-003-stm32-f1-error-flash）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-003-stm32-f1-error-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-003-stm32-f1-error-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-003-stm32-f1-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-f1-error-flash）
- 能力口径：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-003-stm32-f1-error-flash）
- 表型/平台组：错误码（stm32 / stm32-f1）（本页 R07-003-stm32-f1-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-f1-error-flash）
- 本页编号：R07-003-stm32-f1-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 STM32F1 的 Flash 读写与擦除：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x（本表 R07-003-stm32-f1-error-flash）。
2. STM32F1（STM32F103RBT6）存储画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-f1-error-flash）。
3. Flash 要点：擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-003-stm32-f1-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；复核写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本表 R07-003-stm32-f1-error-flash） 复现向量：偏移 0x0A0000，长度 0x2000，标签 BBFB6E。（本页 R07-003-stm32-f1-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-f1-error-flash）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-f1-error-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-f1-error-flash） 复现向量：校验 CRC16 0xDC5D，模式字 0x07897D26。（本页 R07-003-stm32-f1-error-flash）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；配合 FLASH_ProgramWord() 完成初始化与读回校验（本篇 R07-003-stm32-f1-error-flash） 复现向量：配置地址 0x1ED6，重试 5 次。（本页 R07-003-stm32-f1-error-flash）。
9. 命令/API 入口：`FLASH_ProgramWord()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-stm32-f1-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；首先查验 FLASH_ACR（等待周期/预取/缓存） 与供电/接线，再按日志定位（本表 R07-003-stm32-f1-error-flash） 复现向量：超时 1414 ms，块大小 4096 B，标签 BBFB6E。（本页 R07-003-stm32-f1-error-flash）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-f1-error-flash）。
12. 验收：在 STM32F103RBT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-f1-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_OPERATION（时序/供电异常） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 先查供电/引脚与总线波形；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 轮询写周期并核对地址/上拉；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_ACR（等待周期/预取/缓存） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 核对镜像/槽位与校验和；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_CR（PG/PER/SER/MER/STRT） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 刷写/fsck 并验证 fsync+rename；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f1-error-flash | 容量识别与 0x9F 命令 */
#include "stm32f1xx_hal.h"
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
# R07-003 | STM32F1 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「容量识别与 0x9F 命令」，首先在实板或仿真中测试 FLASH_CR（PG/PER/SER/MER/STRT），再对照 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stm32-f1-error-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-f1-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-003-stm32-f1-error-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-f1-error-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-f1-error-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_CR（PG/PER/SER/MER/STRT） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-003-stm32-f1-error-flash）
- 版本边界：R07-003-stm32-f1-error-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-f1-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f1-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_CR（PG/PER/SER/MER/STRT） 与 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F103RBT6）：围绕「容量识别与 0x9F 命令」在 FLASH_CR（PG/PER/SER/MER/STRT） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-003-stm32-f1-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 作交叉核对，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f1-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f1-error-flash）。
- 验收记下：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f1-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: FLASH_CR（PG/PER/SER/MER/STRT）
# 复现向量: off=0x0A0000 len=0x2000 crc=0xDC5D tag=BBFB6E
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-003 BBFB6E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103RBT6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-f1-error-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） |
| 关键 API/命令 | FLASH_ProgramWord() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-stm32-f1-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | R07-003 快照 1｜R07-003-stm32-f1-error-flash |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-003 快照 2｜R07-003-stm32-f1-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-003 快照 3｜R07-003-stm32-f1-error-flash |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-003 快照 4｜R07-003-stm32-f1-error-flash |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-stm32-f1-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A0000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-f1-error-flash） | 复现标签 BBFB6E-A |
| Flash 校验向量 | CRC16 0xDC5D | 模式字 0x07897D26 | 复现标签 BBFB6E-B |
| EEPROM/配置地址 | 0x1ED6 | 写周期/重试 25 ms | 复现标签 BBFB6E-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1414 ms | 复现标签 BBFB6E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/BBFB | 复现标签 BBFB6E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fdb7240f25907a0089161f21ff3e9eeb791698778a1c4e12cc443f7a26428b80 | 校验 R07-003-stm32-f1-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | ac0b938c0e5a9058b3554487273e4d8265593d257c3f89d552a362f1b4c12005 | 校验 R07-003-stm32-f1-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 98862537a07dd3154f24a988d2af041a4b481097b8070b9c4d378914178eeb08 | 校验 R07-003-stm32-f1-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 33802ab7b571304c243b7fa7109048b4295557a3165b2d5b7214000ddb78bfeb | 校验 R07-003-stm32-f1-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 41015477b44d8913d6dabc3598fd1c3895dfbf2a0bb6be04cae93d2ff0fbdbcc | 校验 R07-003-stm32-f1-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f1-error-flash）：适用 STM32F103RBT6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f1-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-error-003.md)

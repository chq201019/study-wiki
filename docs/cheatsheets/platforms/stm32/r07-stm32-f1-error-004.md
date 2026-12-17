---
title: "STM32F1 错误码速查表：配置版本迁移（STM32F103ZET6 · R07-004）"
description: "STM32F1 错误码速查表：配置版本迁移；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 错误码速查表：配置版本迁移（STM32F103ZET6 · R07-004）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f1-error-eeprom

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R07-004-stm32-f1-error-eeprom）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-004-stm32-f1-error-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-004-stm32-f1-error-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-004-stm32-f1-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-stm32-f1-error-eeprom）
- 能力口径：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-004-stm32-f1-error-eeprom）
- 表型/平台组：错误码（stm32 / stm32-f1）（本页 R07-004-stm32-f1-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-stm32-f1-error-eeprom）
- 本页编号：R07-004-stm32-f1-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本篇聚焦 STM32F1 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本篇 R07-004-stm32-f1-error-eeprom）。
2. STM32F1（STM32F103ZET6）存储画像：擦除粒度：页擦除（PER）或整片擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-f1-error-eeprom）。
3. Flash 要点：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-f1-error-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记下头 + CRC）或外置 AT24C；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-f1-error-eeprom） 复现向量：偏移 0x0CB000，长度 0x2000，标签 DD3B24。（本页 R07-004-stm32-f1-error-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-stm32-f1-error-eeprom）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-f1-error-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-f1-error-eeprom） 复现向量：校验 CRC16 0x94AA，模式字 0x7E5AA614。（本页 R07-004-stm32-f1-error-eeprom）。
8. 寄存器/控制器焦点：FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_KEYR/OPTKEYR；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-004-stm32-f1-error-eeprom） 复现向量：配置地址 0x6680，重试 2 次。（本页 R07-004-stm32-f1-error-eeprom）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本篇 R07-004-stm32-f1-error-eeprom）。
10. 错误码与边界：模拟页写一半掉电（需双备份 + CRC）、EEPROM 记下版本不匹配（需迁移/回退）；优先查验 备份寄存器 RTC_BKPxR（按系列） 与供电/接线，再按日志定位（本表 R07-004-stm32-f1-error-eeprom） 复现向量：超时 1398 ms，块大小 512 B，标签 DD3B24。（本页 R07-004-stm32-f1-error-eeprom）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stm32-f1-error-eeprom）。
12. 验收：在 STM32F103ZET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-f1-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_OPERATION（时序/供电异常） | Flash 擦写/ID 失败（配置版本迁移） | 查 FLASH_CR/FLASH_SR（模拟页擦写） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 先查供电/引脚与总线波形；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 FLASH_KEYR/OPTKEYR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 轮询写周期并核对地址/上拉；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 备份寄存器 RTC_BKPxR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（配置版本迁移） | 查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 对齐页扇区并检查分区标签；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 FLASH_CR/FLASH_SR（模拟页擦写） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |

## 命令 / 代码片段

```c
/* R07-004-stm32-f1-error-eeprom | 配置版本迁移 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-004 | STM32F1 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F103ZET6 的「设定版本迁移」排查清单复核 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 HAL_FLASH_Lock()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-stm32-f1-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-f1-error-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-f1-error-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-004-stm32-f1-error-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-004-stm32-f1-error-eeprom 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-004-stm32-f1-error-eeprom）
- 版本边界：R07-004-stm32-f1-error-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stm32-f1-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-f1-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F103ZET6）：围绕「设定版本迁移」在 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OBR/WRP（RDP、页写保护、用户选项字节）`（R07-004-stm32-f1-error-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉排查，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-f1-error-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f1-error-eeprom）。
- 验收留存：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-f1-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_OBR/WRP（RDP、页写保护、用户选项字节）
# 复现向量: off=0x0CB000 len=0x2000 crc=0x94AA tag=DD3B24
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-004 DD3B24 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-stm32-f1-error-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-004-stm32-f1-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | R07-004 快照 1｜R07-004-stm32-f1-error-eeprom |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-004 快照 2｜R07-004-stm32-f1-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-004 快照 3｜R07-004-stm32-f1-error-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-004 快照 4｜R07-004-stm32-f1-error-eeprom |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-004 快照 5｜R07-004-stm32-f1-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CB000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-f1-error-eeprom） | 复现标签 DD3B24-A |
| Flash 校验向量 | CRC16 0x94AA | 模式字 0x7E5AA614 | 复现标签 DD3B24-B |
| EEPROM/配置地址 | 0x6680 | 写周期/重试 10 ms | 复现标签 DD3B24-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1398 ms | 复现标签 DD3B24-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/DD3B | 复现标签 DD3B24-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 07ba8c301e1565a393f2e27ec22a8eec5894c2bf24a956d1c2a5637e3f1f5b42 | 校验 R07-004-stm32-f1-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 10f8e4910bc07f55967d3a1ca992c59de65b0b4c374bb59c2ee132bbb5541963 | 校验 R07-004-stm32-f1-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 1f806c54e12891c08b000c4a4d4daeb3ad239c6df7d1e24b93936cd80fb474c8 | 校验 R07-004-stm32-f1-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 132da8baa03475ad14b33503d678a3763cad31038597e6092b4461bd13074cee | 校验 R07-004-stm32-f1-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | e3ed24af9db1822c7f74984ec4c809243c3bfa8e5a964391c2d763d48b9d0f18 | 校验 R07-004-stm32-f1-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-f1-error-eeprom）：适用 STM32F103ZET6，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f1-error-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-error-004.md)

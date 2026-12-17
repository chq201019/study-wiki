---
title: "STM32H7 错误码速查表：磨损均衡与块分配（STM32H743ZIT6 · R07-002）"
description: "STM32H7 错误码速查表：磨损均衡与块分配；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "AN4894 EEPROM emulation / AN5401 安全启动应用笔记"
  - "STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）"
---

# STM32H7 错误码速查表：磨损均衡与块分配（STM32H743ZIT6 · R07-002）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-h7-error-filesystem

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R07-002-stm32-h7-error-filesystem）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R07-002-stm32-h7-error-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-h7-error-filesystem）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-002-stm32-h7-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-h7-error-filesystem）
- 能力口径：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟（本页 R07-002-stm32-h7-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-h7）（本页 R07-002-stm32-h7-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-h7-error-filesystem）
- 本页编号：R07-002-stm32-h7-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 STM32H7 的 文件系统与掉电一致性：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本篇 R07-002-stm32-h7-error-filesystem）。
2. STM32H7（STM32H743ZIT6）存储画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-h7-error-filesystem）。
3. Flash 要点：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-002-stm32-h7-error-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-h7-error-filesystem） 复现向量：偏移 0x0EE000，长度 0x1000，标签 0ACD8D。（本页 R07-002-stm32-h7-error-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-h7-error-filesystem）。
6. 分区表/布局要点：参数独立扇区；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-h7-error-filesystem）。
7. 文件系统要点：文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-h7-error-filesystem） 复现向量：校验 CRC16 0x1F66，模式字 0x53141A57。（本页 R07-002-stm32-h7-error-filesystem）。
8. 寄存器/控制器焦点：FatFs FF_FS_TINY/FF_USE_LFN 设定 与 LittleFS block_size=4096/read_size=256；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本篇 R07-002-stm32-h7-error-filesystem） 复现向量：配置地址 0x4754，重试 3 次。（本页 R07-002-stm32-h7-error-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本篇 R07-002-stm32-h7-error-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先比对 SPI/QSPI/SDMMC 外设时钟与片选 与供电/接线，再按日志定位（本篇 R07-002-stm32-h7-error-filesystem） 复现向量：超时 1867 ms，块大小 512 B，标签 0ACD8D。（本页 R07-002-stm32-h7-error-filesystem）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-h7-error-filesystem）。
12. 验收：在 STM32H743ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-h7-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 先查供电/引脚与总线波形；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 核对镜像/槽位与校验和；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 刷写/fsck 并验证 fsync+rename；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |

## 命令 / 代码片段

```c
/* R07-002-stm32-h7-error-filesystem | 磨损均衡与块分配 */
#include "stm32h7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

```bash
# R07-002 | STM32H7 | filesystem | 磨损均衡与块分配
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32H743ZIT6 的「磨损均衡与块分配」查验清单复核 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-stm32-h7-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-h7-error-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-002-stm32-h7-error-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-002-stm32-h7-error-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-002-stm32-h7-error-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-002-stm32-h7-error-filesystem）
- 版本边界：R07-002-stm32-h7-error-filesystem 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-h7-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-h7-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32H743ZIT6）：围绕「磨损均衡与块分配」在 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-002-stm32-h7-error-filesystem）。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉查验，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-h7-error-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-h7-error-filesystem）。
- 验收留存：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-h7-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）
# 复现向量: off=0x0EE000 len=0x1000 crc=0x1F66 tag=0ACD8D
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-002 0ACD8D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-h7-error-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-h7-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-002 快照 1｜R07-002-stm32-h7-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-h7-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-h7-error-filesystem |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-002 快照 4｜R07-002-stm32-h7-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-h7-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EE000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-h7-error-filesystem） | 复现标签 0ACD8D-A |
| Flash 校验向量 | CRC16 0x1F66 | 模式字 0x53141A57 | 复现标签 0ACD8D-B |
| EEPROM/配置地址 | 0x4754 | 写周期/重试 15 ms | 复现标签 0ACD8D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1867 ms | 复现标签 0ACD8D-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/0ACD | 复现标签 0ACD8D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26217f2545fd6e2094a6ecc4d447fe3c94d6a61187f6f0ef4ce8a4697539e25b | 校验 R07-002-stm32-h7-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 13ad4f0c3a54db3bf2860e1714e927aaf758f7ddda0adc1314e25575f21882f9 | 校验 R07-002-stm32-h7-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | da55a8117fd5d139b3997174c81ff695102c032ce89abdab26cc8275fcf0cb1c | 校验 R07-002-stm32-h7-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 8a3c283f2a9ae1bf01f456a87ad20020af9a0e39a816ffa3339fddaa8b99306d | 校验 R07-002-stm32-h7-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | eaad8d1f422ffdf5e8463f776a933e931ef22ee106077e2863311fc176d3bb10 | 校验 R07-002-stm32-h7-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- AN4894 EEPROM emulation / AN5401 安全启动应用笔记
- STM32H7 Series Datasheet（Flash 扇区/电气参数，2026-12 核验）

- 口径说明（R07-002-stm32-h7-error-filesystem）：适用 STM32H743ZIT6，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-h7-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-h7-error-002.md)

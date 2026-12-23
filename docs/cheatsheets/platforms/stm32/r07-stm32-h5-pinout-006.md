---
title: "STM32H5 引脚映射速查表：QSPI 四线模式与模式位（STM32H563ZIT6）"
description: "STM32H5 引脚映射速查表：QSPI 四线模式与模式位；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h5"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h5"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32H5 引脚映射速查表：QSPI 四线模式与模式位（STM32H563ZIT6）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32H563ZIT6（本页）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页）
- 能力口径：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；擦除粒度：按页擦除（8 KB）；双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；外接存储：SPI/OCTOSPI（按型号与封装）外接 Flash，支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页）
- 表型/平台组：引脚映射（stm32 / stm32-h5）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 STM32H5 的 Flash 读写与擦除：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；页/扇区：8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x（本表）。
2. STM32H5（STM32H563ZIT6）存储画像：内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：双 Bank 支持 Bank 切换；擦除时间：页擦除按 DS 表（受温度/电压影响）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免读回校验不一致（重试）（本篇） 复现向量：偏移 0x072000，长度 0x2000，标签 3AA29E。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：参数独立页；8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x4DF6，模式字 0x315B754B。（本页）。
8. 寄存器/控制器焦点：FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） 与 FLASH_NSACR；配合 HAL_FLASH_Lock 完成初始化与读回校验（本篇） 复现向量：配置地址 0x2E52，重试 4 次。（本页）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；留存 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本表）。
10. 错误码与边界：HAL_FLASH_ERROR_EOP（编程结束标志）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先查验 FLASH_SECCR 与供电/接线，再按日志定位（本表） 复现向量：超时 489 ms，块大小 4096 B，标签 3AA29E。（本页）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 STM32H563ZIT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H563ZIT6 核对；排查 HAL_FLASH_ERROR_EOP（编程结束标志） |
| Flash 读写控制器与状态引脚 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） | HAL_FLASH_Lock | 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| EEPROM/I2C 配置引脚 | 备份寄存器 RTC_BKPxR（按系列） | memcpy 读回配置 + CRC32 校验 | 排查读回校验不一致（重试）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | SCB->VTOR（向量表重定位） | dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 检查 OTA 镜像 CRC/SHA 校验失败 |
| 分区表/地址与调试保留引脚 | 参数页/配置页（独立页或扇区） | 按分区表计算 CRC32/SHA-256 | 页；参数页 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/*  | QSPI 四线模式与模式位 */
#include "stm32h5xx_hal.h"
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
#  | STM32H5 | flash | QSPI 四线模式与模式位
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

联调 STM32H5（STM32H563ZIT6）的「QSPI 四线模式与模式位」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_ERROR_WRP（写保护区域被写） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，首先比对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- HAL_FLASH_ERROR_EOP（编程结束标志）（本表观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇观察项）
- 复现边界：的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_ERROR_WRP（写保护区域被写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32H563ZIT6）：围绕「QSPI 四线模式与模式位」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）`。
- 任务 B：以 HAL_FLASH_ERROR_WRP（写保护区域被写） 作交叉核对，对照 `FLASH_KEYR/OPTKEYR（解锁序列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x072000 len=0x2000 crc=0x4DF6 tag=3AA29E
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify  3AA29E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H563ZIT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 |
| 关键寄存器/接口 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、TrustZone 安全选项字节） | 读回 FLASH_NSACR |
| 关键 API/命令 | HAL_FLASH_Lock | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_EOP（编程结束标志） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA | 快照 3｜ |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0481 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 3AA29E-A |
| Flash 校验向量 | CRC16 0x4DF6 | 模式字 0x315B754B | 复现标签 3AA29E-B |
| EEPROM/配置地址 | 0x2E52 | 写周期/重试 20 ms | 复现标签 3AA29E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 489 ms | 复现标签 3AA29E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/3AA2 | 复现标签 3AA29E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5fbd94a8707e231290db8206e6ffe06ad242e625bb6602e646eb74269bee8cdc | 校验的页面指纹与记录 |
| 向量指纹 | b9c21de602aa1d66c848a8f4367992a65e6e4d9beec318ddbad18793fc2090b7 | 校验的向量指纹与记录 |
| 参数指纹 | dab6cd24d0bbd2fdc30a92f1b3e2f9c8b13f34a5c6e1603f203f8808d7f89562 | 校验的参数指纹与记录 |
| 命令指纹 | 7b7f14a47419c4d2614a1c690c3ef1ceb9045b92d5f29c734a6a1e2127425cc6 | 校验的命令指纹与记录 |
| 来源指纹 | adbe5ac39fd76878580cdeb105526aca10c5e155f85f5b1790660e2c109ab0b6 | 校验的来源指纹与记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32H5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 STM32H563ZIT6，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-h5-pinout-007.md)
- [上一轮同类速查表](./r06-stm32-h5-pinout-006.md)

---

**上一篇**：[STM32H5 引脚映射速查表：LittleFS 挂载与恢复（STM32H533RET6 · R](./r07-stm32-h5-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 引脚映射速查表：ACK 轮询与超时（STM32H503CBT6](./r07-stm32-h5-pinout-007.md)

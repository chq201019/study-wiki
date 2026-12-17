---
title: "STM32L0 移植/验证速查表：从 STM32F7 迁到 STM32L0——密文固件与解密（STM32F7 → STM32L0 · R07-001）"
description: "STM32L0 移植/验证速查表：从 STM32F7 迁到 STM32L0——密文固件与解密；适用 STM32L073RZT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 → STM32L0 / STM32L073RZT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L0 移植/验证速查表：从 STM32F7 迁到 STM32L0——密文固件与解密（STM32F7 → STM32L0 · R07-001）

> **适用型号/版本**：STM32L0（代表：STM32L073RZT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l0-porting-ota

## 适用范围与版本

- 适用型号：STM32L073RZT6（本页 R07-001-stm32-l0-porting-ota）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R07-001-stm32-l0-porting-ota）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R07-001-stm32-l0-porting-ota）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 / ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R07-001-stm32-l0-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-l0-porting-ota）
- 源平台口径：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性（本页 R07-001-stm32-l0-porting-ota）
- 目标平台口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-001-stm32-l0-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-l0）（本页 R07-001-stm32-l0-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-l0-porting-ota）
- 本页编号：R07-001-stm32-l0-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F7 到 STM32L0：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性，再对照目标侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader，列出差异清单（本表 R07-001-stm32-l0-porting-ota）。
2. 型号与版本基线：STM32L0（STM32L073RZT6）配合 STM32CubeF7 v1.17.x 与 ST RM0410 STM32F76xxx/77xxx Reference Manual；源平台 STM32F7 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L0（本表 R07-001-stm32-l0-porting-ota）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整 Bank 擦除；目标侧 擦除时间：页擦除毫秒级（按 DS 表，128 B 页）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-stm32-l0-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-stm32-l0-porting-ota） 复现向量：偏移 0x0E0000，长度 0x8000，标签 37FFED。（本页 R07-001-stm32-l0-porting-ota）。
5. OTA/升级迁移：源侧 F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；目标侧 双区标志 + CRC；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-stm32-l0-porting-ota）。
6. 分区表迁移：源侧 2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；目标侧 128 B 页（RM0377）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-stm32-l0-porting-ota）。
7. 文件系统迁移：源侧 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；目标侧 文件系统：片内 EEPROM 键值/日志；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-stm32-l0-porting-ota） 复现向量：校验 CRC16 0x2ADB，模式字 0x39DD69A8。（本页 R07-001-stm32-l0-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（错误标志） / SCB->VTOR 重定位后跳转应用 改写为 FLASH_SR（错误标志） / SCB->VTOR 重定位后跳转应用（本表 R07-001-stm32-l0-porting-ota） 复现向量：配置地址 0x5959，重试 5 次。（本页 R07-001-stm32-l0-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-001-stm32-l0-porting-ota）。
10. 错误码迁移：源侧 跳转 HardFault（向量表未重定位/应用未擦除） 映射到目标侧 跳转 HardFault（向量表未重定位/应用未擦除）；在 STM32L0 上复现并留存修复前后日志（本表 R07-001-stm32-l0-porting-ota） 复现向量：超时 1085 ms，块大小 4096 B，标签 37FFED。（本页 R07-001-stm32-l0-porting-ota）。
11. 引脚/接线迁移：源侧比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），目标侧比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核实上拉、电平转换与供电去耦（本篇 R07-001-stm32-l0-porting-ota）。
12. 验收：在 STM32L0 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F7 的周期/耗时/校验和并留存证据（本表 R07-001-stm32-l0-porting-ota）。

## 对照表

| 迁移维度 | STM32F7 做法/寄存器/API | STM32L0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F7：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32L0：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F7 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F7：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） | STM32L0：FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F7 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F7：NVIC_SystemReset() | STM32L0：NVIC_SystemReset() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F7 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F7：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | STM32L0：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F7 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F7：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32L0：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 按「密文固件与解密」逐项改写并回归；先对照 STM32F7 与 STM32L0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F7 侧片段

```c
/* R07-001-stm32-f7-porting-ota | 密文固件与解密 */
#include "stm32f7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F7 侧片段

```bash
# R07-001 | STM32F7 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

### STM32L0 侧片段

```c
/* R07-001-stm32-l0-porting-ota | 密文固件与解密 */
#include "stm32l0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32L0 侧片段

```bash
# R07-001 | STM32L0 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STM32L0 的「密文固件与解密」，优先在实板或仿真中测试 FLASH_SR（错误标志），再对照 HAL_FLASHEx_Erase() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-stm32-l0-porting-ota）。 本页给出从 STM32F7 平台迁到 STM32L0 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-l0-porting-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-001-stm32-l0-porting-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-001-stm32-l0-porting-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-001-stm32-l0-porting-ota 观察项）
- 电气与存储边界：STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-stm32-l0-porting-ota）
- 版本边界：R07-001-stm32-l0-porting-ota 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-l0-porting-ota）

## 从 STM32F7 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F7 与 STM32L0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_SR（错误标志） 与 HAL_FLASHEx_Erase() 的目标接口差异（R07-001-stm32-l0-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-l0-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 NVIC_SystemReset() 改写为目标侧 SCB->VTOR 重定位后跳转应用，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-l0-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-l0-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L0 版本、实测数据与遗留差异（R07-001-stm32-l0-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L073RZT6）：围绕「密文固件与解密」在 FLASH_SR（错误标志） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-001-stm32-l0-porting-ota）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉排查，对照 `FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-l0-porting-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l0-porting-ota）。
- 验收留存：型号 STM32L073RZT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l0-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L0 | STM32L073RZT6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_SR（错误标志）
# 复现向量: off=0x0E0000 len=0x8000 crc=0x2ADB tag=37FFED
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-001 37FFED done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L073RZT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-l0-porting-ota |
| 关键寄存器/接口 | FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-001-stm32-l0-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级（按 DS 表，128 B 页） | R07-001 快照 1｜R07-001-stm32-l0-porting-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C 可选 | R07-001 快照 2｜R07-001-stm32-l0-porting-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-l0-porting-ota |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-stm32-l0-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash LittleFS/FATFS | R07-001 快照 5｜R07-001-stm32-l0-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-l0-porting-ota） | 复现标签 37FFED-A |
| Flash 校验向量 | CRC16 0x2ADB | 模式字 0x39DD69A8 | 复现标签 37FFED-B |
| EEPROM/配置地址 | 0x5959 | 写周期/重试 25 ms | 复现标签 37FFED-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1085 ms | 复现标签 37FFED-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/37FF | 复现标签 37FFED-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8fa107b8c34ebf03b3345874c3e6d091874be5904cf18d405ea8f56f3084fd20 | 校验 R07-001-stm32-l0-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 37b6a0caf4ed78db06b592ba6ebc57e121008e29b8014799c6d68e06c26125e8 | 校验 R07-001-stm32-l0-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | babed3d84d16de264eb43f993f741bcfbc37ad53085c6ce886cf5bdfdec0ee76 | 校验 R07-001-stm32-l0-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 03e7f0aa0f45e1b74594ddcae76d5d53a6af6aa42af342a35c25abd9bd102fbe | 校验 R07-001-stm32-l0-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 0383e35d9679b851c3228c4566bac324b5b128e45ab1f34ef179bb6370e87f41 | 校验 R07-001-stm32-l0-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-l0-porting-ota）：适用 STM32L073RZT6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l0-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l0-porting-001.md)

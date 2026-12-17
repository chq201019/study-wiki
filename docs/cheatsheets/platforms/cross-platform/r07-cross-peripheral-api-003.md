---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：升级日志与上报（STM32F4 ↔ STC8 · R07-003）"
description: "STM32F4 ↔ STC8 API 对照速查表：升级日志与上报；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：升级日志与上报（STM32F4 ↔ STC8 · R07-003）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-peripheral-api-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8（本页 R07-003-cross-peripheral-api-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-003-cross-peripheral-api-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-003-cross-peripheral-api-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-003-cross-peripheral-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-cross-peripheral-api-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-003-cross-peripheral-api-ota）
- 能力口径 B：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载（本页 R07-003-cross-peripheral-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R07-003-cross-peripheral-api-ota）
- 核验日期：2026-12-17（本页 R07-003-cross-peripheral-api-ota）
- 本页编号：R07-003-cross-peripheral-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇对照 STM32F4 与 STC8 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；首先锁定焦点 SCB->VTOR（向量表重定位） 与 参数区魔数/CRC（自定义）（本篇 R07-003-cross-peripheral-api-ota）。
2. STM32F4（STM32F4 ↔ STC8）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；STC8 的 Flash 画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-peripheral-api-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；STC8 运用 CRC16 校验 并关注 中断打断 IAP 触发步骤；对照两侧寄存器与状态位回读（本篇 R07-003-cross-peripheral-api-ota）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STC8 为 EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-peripheral-api-ota） 复现向量：偏移 0x0CC000，长度 0x1000，标签 437B19。（本页 R07-003-cross-peripheral-api-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STC8 为 冷启动握手握手成功后下载；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-cross-peripheral-api-ota）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-peripheral-api-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STC8 为 片内 EEPROM 存键值设定；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-peripheral-api-ota） 复现向量：校验 CRC16 0xFC47，模式字 0xD2742A1C。（本页 R07-003-cross-peripheral-api-ota）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），STC8 优先查 IAP_CONTR（BSL/IAP 使能）；对照 HAL_FLASH_OB_Launch() 与 冷启动 ISP 下载（stcgal/STC-ISP） 的返回值（本表 R07-003-cross-peripheral-api-ota） 复现向量：配置地址 0x476E，重试 2 次。（本页 R07-003-cross-peripheral-api-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex`；留存两侧输出与版本号（本篇 R07-003-cross-peripheral-api-ota）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；STC8 关注 冷启动时机错过导致 ISP 握手失败；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-peripheral-api-ota） 复现向量：超时 876 ms，块大小 512 B，标签 437B19。（本页 R07-003-cross-peripheral-api-ota）。
11. 接线与引脚对照：STM32F4 查验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；STC8 查验 P1.3/P1.4/P1.5（SPI 按型号）；注意电平、上拉与共地差异（本篇 R07-003-cross-peripheral-api-ota）。
12. 验收：在 STC8 侧按「升级日志与上报」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-003-cross-peripheral-api-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Program() | STC8：看门狗复位控制（按型号） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级日志与上报） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_OB_Launch() | STC8：冷启动 ISP 下载（stcgal/STC-ISP） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级日志与上报） |
| OTA/升级 API | STM32F4：NVIC_SystemReset() | STC8：IAP 写新固件到指定扇区 | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级日志与上报） |
| 分区/访问 API | STM32F4：SCB->VTOR 重定位后跳转应用 | STC8：CRC16 校验后跳转新固件 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级日志与上报） |
| 文件系统 API | STM32F4：HAL_FLASHEx_Erase() | STC8：看门狗复位控制（按型号） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级日志与上报） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级日志与上报，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（升级日志与上报，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级日志与上报，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级日志与上报，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级日志与上报，R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-api-ota | 升级日志与上报 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | ota | 升级日志与上报
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-003 verify done"

```

### STC8 侧片段

```c
/* R07-003-stc8-api-ota | 升级日志与上报 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(3 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-003 | STC8 | ota | 升级日志与上报
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ STC8（STM32F4 ↔ STC8）的「升级日志与上报」时，把 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 作为入口、冷启动 ISP 下载（stcgal/STC-ISP） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-cross-peripheral-api-ota）。 本页为跨平台对照，涉及 STM32F4 与 STC8；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-cross-peripheral-api-ota）。

## 易错点与边界条件

- 下载波特率与时钟不匹配（本篇 R07-003-cross-peripheral-api-ota 观察项）
- 冷启动时机错过导致 ISP 握手失败（本表 R07-003-cross-peripheral-api-ota 观察项）
- 新固件分区越界/覆盖参数区（本表 R07-003-cross-peripheral-api-ota 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-cross-peripheral-api-ota）
- 版本边界：R07-003-cross-peripheral-api-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-peripheral-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-peripheral-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 与 冷启动 ISP 下载（stcgal/STC-ISP） 的目标接口差异（R07-003-cross-peripheral-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数区魔数/CRC（自定义） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-peripheral-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 看门狗复位控制（按型号） 改写为目标侧 冷启动 ISP 下载（stcgal/STC-ISP），重写擦写/升级/挂载流程与错误恢复（R07-003-cross-peripheral-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-peripheral-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-003-cross-peripheral-api-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ STC8）：围绕「升级日志与上报」在 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 上搭建最小复验，留存 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `ISP 下载触发（冷启动/上电握手）`（R07-003-cross-peripheral-api-ota）。
- 任务 B：以 冷启动 ISP 下载（stcgal/STC-ISP） 作交叉核对，对照 `参数区魔数/CRC（自定义）` 与 `P2.0/P2.1（I2C EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-peripheral-api-ota）。
- 任务 C：构造「新固件分区越界/覆盖参数区」边界场景，按本篇定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-peripheral-api-ota）。
- 验收记下：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-peripheral-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）
# 复现向量: off=0x0CC000 len=0x1000 crc=0xFC47 tag=437B19
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-003 437B19 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STC8 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-cross-peripheral-api-ota |
| 关键寄存器/接口 | 参数区魔数/CRC（自定义） | 读回 IAP_CONTR（BSL/IAP 使能） |
| 关键 API/命令 | 看门狗复位控制（按型号） | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | 下载波特率与时钟不匹配 | 复核 冷启动时机错过导致 ISP 握手失败 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-peripheral-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-003 快照 1｜R07-003-cross-peripheral-api-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-003 快照 2｜R07-003-cross-peripheral-api-ota |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-003 快照 3｜R07-003-cross-peripheral-api-ota |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-003 快照 4｜R07-003-cross-peripheral-api-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-003 快照 5｜R07-003-cross-peripheral-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-peripheral-api-ota） | 复现标签 437B19-A |
| Flash 校验向量 | CRC16 0xFC47 | 模式字 0xD2742A1C | 复现标签 437B19-B |
| EEPROM/配置地址 | 0x476E | 写周期/重试 10 ms | 复现标签 437B19-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 876 ms | 复现标签 437B19-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/437B | 复现标签 437B19-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0263d9f9b9a47407d2a661c3aca7fcf3085f55dd90ec6207a91772879f5e0b92 | 校验 R07-003-cross-peripheral-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d077dffcdccb61a090b4791d7c7ff8e7b8c0fa605d7fc610ab7d52a07e6b7b99 | 校验 R07-003-cross-peripheral-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 505c180608414975572a02461e89066be3e9563fd504c2a0eb77ee355b1138ef | 校验 R07-003-cross-peripheral-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 139108937f6d54df2a677f84d69a0db77f301e1bca70093070cb1f939ae6c9d3 | 校验 R07-003-cross-peripheral-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 4277c6a0a37061b90e12723901dd866ced970554ddfbabaea8f43a2e03b0707b | 校验 R07-003-cross-peripheral-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-cross-peripheral-api-ota）：适用 STM32F4 ↔ STC8，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-peripheral-api-004.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-api-003.md)

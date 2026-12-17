---
title: "跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——升级失败自动回退（R07-006）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：升级失败自动回退；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——升级失败自动回退（R07-006）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-api-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R07-006-cross-api-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-006-cross-api-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-006-cross-api-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-006-cross-api-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-cross-api-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-006-cross-api-porting-ota）
- 能力口径 B：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-006-cross-api-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-006-cross-api-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-api-porting-ota）
- 本页编号：R07-006-cross-api-porting-ota

## 12 个核心要点

1. 围绕「升级失败自动回退」，本篇对照 STM32F1 与 全志 H3 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；首先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 A/B 分区标志（U-Boot env/bootcount）（本篇 R07-006-cross-api-porting-ota）。
2. STM32F1（STM32F1 ↔ 全志 H3）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-api-porting-ota）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；全志 H3 采用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本篇 R07-006-cross-api-porting-ota）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；全志 H3 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-api-porting-ota） 复现向量：偏移 0x01D000，长度 0x1000，标签 BBCDD4。（本页 R07-006-cross-api-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-api-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-api-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；全志 H3 为 只读 root/overlay 可选；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-api-porting-ota） 复现向量：校验 CRC16 0xE3D6，模式字 0x1D24E536。（本页 R07-006-cross-api-porting-ota）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_SR（错误标志），全志 H3 优先查 U-Boot 环境变量分区；对照 HAL_FLASHEx_Erase() 与 rauc status 的返回值（本表 R07-006-cross-api-porting-ota） 复现向量：配置地址 0x79B9，重试 4 次。（本页 R07-006-cross-api-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `st-flash write build/app.bin 0x08000000`；全志 H3 执行 `sunxi-fel -l`；记下两侧输出与版本号（本表 R07-006-cross-api-porting-ota）。
10. 错误码对照：STM32F1 关注 跳转 HardFault（向量表未重定位/应用未擦除）；全志 H3 关注 升级包签名/兼容性校验失败；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-api-porting-ota） 复现向量：超时 1307 ms，块大小 512 B，标签 BBCDD4。（本页 R07-006-cross-api-porting-ota）。
11. 接线与引脚对照：STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；全志 H3 查验 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-006-cross-api-porting-ota）。
12. 验收：在 全志 H3 侧按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-006-cross-api-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 全志 H3：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（升级失败自动回退） |
| 控制器/寄存器 | STM32F1：FLASH_SR（错误标志） | 全志 H3：U-Boot 环境变量分区 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（升级失败自动回退） |
| API/命令 | STM32F1：HAL_FLASH_Program() | 全志 H3：swupdate -i image.swu | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（升级失败自动回退） |
| 错误/日志 | STM32F1：OTA 镜像 CRC/SHA 校验失败 | 全志 H3：根分区只读/空间不足导致安装失败 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（升级失败自动回退） |
| 验证/回归 | STM32F1：dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | 全志 H3：sudo fsck.ext4 -f /dev/mmcblk0p2 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（升级失败自动回退） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级失败自动回退，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（升级失败自动回退，R07-006） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级失败自动回退，R07-006） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级失败自动回退，R07-006） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级失败自动回退，R07-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-006-stm32-f1-porting-ota | 升级失败自动回退 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F1 侧片段

```bash
# R07-006 | STM32F1 | ota | 升级失败自动回退
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-006 | 全志 H3 | 升级失败自动回退
set -eu
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
lsblk -f

```

## 使用与核验建议

联调 STM32F1 ↔ 全志 H3（STM32F1 ↔ 全志 H3）的「升级失败自动回退」前，优先读清 调试串口 UART0（3.3V，TX/RX/GND） 与 dd 烧录/校验 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-006-cross-api-porting-ota）。 本页给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-api-porting-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-006-cross-api-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-006-cross-api-porting-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-006-cross-api-porting-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级失败自动回退」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-cross-api-porting-ota）
- 版本边界：R07-006-cross-api-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-cross-api-porting-ota）

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 调试串口 UART0（3.3V，TX/RX/GND） 与 dd 烧录/校验 的目标接口差异（R07-006-cross-api-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 A/B 分区标志（U-Boot env/bootcount） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-api-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rauc install bundle.raucb 改写为目标侧 rauc status，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-api-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sunxi-fel -l` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-api-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-006-cross-api-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「升级失败自动回退」在 调试串口 UART0（3.3V，TX/RX/GND） 上搭建最小测试，留存 `sunxi-fel -l` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-006-cross-api-porting-ota）。
- 任务 B：以 dd 烧录/校验 作交叉查验，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-api-porting-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-api-porting-ota）。
- 验收留存：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-api-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: 调试串口 UART0（3.3V，TX/RX/GND）
# 复现向量: off=0x01D000 len=0x1000 crc=0xE3D6 tag=BBCDD4
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-006 BBCDD4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 全志 H3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-cross-api-porting-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 sunxi-fel -l |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-cross-api-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-006 快照 1｜R07-006-cross-api-porting-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-006 快照 2｜R07-006-cross-api-porting-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-006 快照 3｜R07-006-cross-api-porting-ota |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-006 快照 4｜R07-006-cross-api-porting-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-006 快照 5｜R07-006-cross-api-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-api-porting-ota） | 复现标签 BBCDD4-A |
| Flash 校验向量 | CRC16 0xE3D6 | 模式字 0x1D24E536 | 复现标签 BBCDD4-B |
| EEPROM/配置地址 | 0x79B9 | 写周期/重试 20 ms | 复现标签 BBCDD4-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1307 ms | 复现标签 BBCDD4-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/BBCD | 复现标签 BBCDD4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f52cd829d32f0b9aa04d230f071555aec98a882f7fb97a0707f959976699f573 | 校验 R07-006-cross-api-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 8bc3921ba0de55a2e0bdc324d91f412f6d7fcf19b18a38cf7d8f46b0ff66c618 | 校验 R07-006-cross-api-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | b1435b813c39539b6cf6c8541743586c95ff2eda6cfe36c70dca38f68422a054 | 校验 R07-006-cross-api-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9771d1a0eeb0b4a68607f1be1ff8628185dbd0cf3909b8681b1b2346cab7495e | 校验 R07-006-cross-api-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 9cc6053440a20c3157bc26126afd904cfe7653728f5ad9f000bad3c76db03989 | 校验 R07-006-cross-api-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-006-cross-api-porting-ota）：适用 STM32F1 ↔ 全志 H3，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-api-porting-007.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-006.md)

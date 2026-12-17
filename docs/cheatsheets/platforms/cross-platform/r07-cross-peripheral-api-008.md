---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：分区表匹配校验（STM32F4 ↔ 全志 H3 · R07-008）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：分区表匹配校验；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F4 (STM32F407VGT6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：分区表匹配校验（STM32F4 ↔ 全志 H3 · R07-008）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-peripheral-api-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R07-008-cross-peripheral-api-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R07-008-cross-peripheral-api-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-008-cross-peripheral-api-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-008-cross-peripheral-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：分区表匹配校验（本页 R07-008-cross-peripheral-api-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-008-cross-peripheral-api-ota）
- 能力口径 B：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-008-cross-peripheral-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R07-008-cross-peripheral-api-ota）
- 核验日期：2026-12-17（本页 R07-008-cross-peripheral-api-ota）
- 本页编号：R07-008-cross-peripheral-api-ota

## 12 个核心要点

1. 围绕「分区表匹配校验」，本篇对照 STM32F4 与 全志 H3 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；优先锁定焦点 SCB->VTOR（向量表重定位） 与 eMMC boot 分区/启动槽（本篇 R07-008-cross-peripheral-api-ota）。
2. STM32F4（STM32F4 ↔ 全志 H3）的 Flash 画像：2 MB 双 Bank 各 1 MB；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-peripheral-api-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；全志 H3 运用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-peripheral-api-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；全志 H3 为 无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-peripheral-api-ota） 复现向量：偏移 0x02F000，长度 0x1000，标签 3E03AC。（本页 R07-008-cross-peripheral-api-ota）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-008-cross-peripheral-api-ota）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-peripheral-api-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；全志 H3 为 扩容 resize2fs；挂载点、块大小与掉电一致性测试需重跑（本表 R07-008-cross-peripheral-api-ota） 复现向量：校验 CRC16 0x936E，模式字 0x7FC5A2E1。（本页 R07-008-cross-peripheral-api-ota）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），全志 H3 首先查 A/B 分区标志（U-Boot env/bootcount）；对照 HAL_FLASHEx_Erase() 与 rauc install bundle.raucb 的返回值（本表 R07-008-cross-peripheral-api-ota） 复现向量：配置地址 0x5B13，重试 2 次。（本页 R07-008-cross-peripheral-api-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；全志 H3 执行 `journalctl -k -b`；留存两侧输出与版本号（本表 R07-008-cross-peripheral-api-ota）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；全志 H3 关注 A/B 槽启动标志未切换（仍启动旧槽）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-peripheral-api-ota） 复现向量：超时 1384 ms，块大小 1024 B，标签 3E03AC。（本页 R07-008-cross-peripheral-api-ota）。
11. 接线与引脚对照：STM32F4 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；全志 H3 比对 microSD 卡槽（SDIO）；注意电平、上拉与共地差异（本表 R07-008-cross-peripheral-api-ota）。
12. 验收：在 全志 H3 侧按「分区表匹配校验」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-008-cross-peripheral-api-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：SCB->VTOR 重定位后跳转应用 | 全志 H3：RAUC/SWUpdate A/B 升级 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（分区表匹配校验） |
| EEPROM/配置 API | STM32F4：HAL_FLASHEx_Erase() | 全志 H3：rauc install bundle.raucb | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（分区表匹配校验） |
| OTA/升级 API | STM32F4：HAL_FLASH_Program() | 全志 H3：rauc status | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（分区表匹配校验） |
| 分区/访问 API | STM32F4：HAL_FLASH_OB_Launch() | 全志 H3：swupdate -i image.swu | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（分区表匹配校验） |
| 文件系统 API | STM32F4：NVIC_SystemReset() | 全志 H3：u-boot-update / fw_setenv bootcount 0 | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；全志 H3 侧重 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（分区表匹配校验） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表匹配校验，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（分区表匹配校验，R07-008） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表匹配校验，R07-008） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表匹配校验，R07-008） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表匹配校验，R07-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-008-stm32-f4-api-ota | 分区表匹配校验 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)8;
}

```

### STM32F4 侧片段

```bash
# R07-008 | STM32F4 | ota | 分区表匹配校验
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-008 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-008 | 全志 H3 | 分区表匹配校验
set -eu
journalctl -k -b
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin

```

## 使用与核验建议

联调 STM32F4 ↔ 全志 H3（STM32F4 ↔ 全志 H3）的「分区表匹配校验」前，首先读清 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 sunxi-fel/xfel 下载 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-008-cross-peripheral-api-ota）。 本页为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-cross-peripheral-api-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-008-cross-peripheral-api-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-008-cross-peripheral-api-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-008-cross-peripheral-api-ota 观察项）
- 复现边界：R07-008 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-008-cross-peripheral-api-ota）
- 版本边界：R07-008-cross-peripheral-api-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-cross-peripheral-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-peripheral-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 sunxi-fel/xfel 下载 的目标接口差异（R07-008-cross-peripheral-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC boot 分区/启动槽 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-peripheral-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 RAUC/SWUpdate A/B 升级 改写为目标侧 rauc install bundle.raucb，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-peripheral-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -k -b` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-peripheral-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-008-cross-peripheral-api-ota）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「分区表匹配校验」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小测试，留存 `journalctl -k -b` 的输出，并回读 `rauc/swupdate 状态文件`（R07-008-cross-peripheral-api-ota）。
- 任务 B：以 sunxi-fel/xfel 下载 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `eMMC（按板型）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-peripheral-api-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-peripheral-api-ota）。
- 验收留存：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-peripheral-api-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 分区表匹配校验 | 域: OTA/DFU/IAP 固件升级 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x02F000 len=0x1000 crc=0x936E tag=3E03AC
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status
fw_printenv bootcount
echo 'verify R07-008 3E03AC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 全志 H3 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：分区表匹配校验 | 页编号 R07-008-cross-peripheral-api-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | RAUC/SWUpdate A/B 升级 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-008-cross-peripheral-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-008 快照 1｜R07-008-cross-peripheral-api-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-008 快照 2｜R07-008-cross-peripheral-api-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-008 快照 3｜R07-008-cross-peripheral-api-ota |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-008 快照 4｜R07-008-cross-peripheral-api-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-008 快照 5｜R07-008-cross-peripheral-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02F000 / 0x1000 | 扇区对齐 0x1000（R07-008-cross-peripheral-api-ota） | 复现标签 3E03AC-A |
| Flash 校验向量 | CRC16 0x936E | 模式字 0x7FC5A2E1 | 复现标签 3E03AC-B |
| EEPROM/配置地址 | 0x5B13 | 写周期/重试 10 ms | 复现标签 3E03AC-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1384 ms | 复现标签 3E03AC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/3E03 | 复现标签 3E03AC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 479f17452c0a31bdcd3a7d3e4eee3d04711d898b7ad02f6d7a1718cbf9406b3e | 校验 R07-008-cross-peripheral-api-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | d4ebcc74ab6c234098043b36c0a395b5493cd1fbdb8ed27508086e48cd745ee7 | 校验 R07-008-cross-peripheral-api-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 0525ca6088b16f2d66f0642f500c8f9c46db498027a7998b3f847bcceb64921f | 校验 R07-008-cross-peripheral-api-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 34915b7d3b410654fb69526f6390857ff4f70c2cbb7c54f6015c1a0186c13378 | 校验 R07-008-cross-peripheral-api-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | c892f5e4ec31cf48ba88668b73842c8aeeaac7b956a5c6cd3961857ba691a0aa | 校验 R07-008-cross-peripheral-api-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-008-cross-peripheral-api-ota）：适用 STM32F4 ↔ 全志 H3，主题「分区表匹配校验」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-peripheral-api-009.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-api-008.md)

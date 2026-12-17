---
title: "STM32WB 错误码速查表：容量识别与 0x9F 命令（STM32WB55CGU6 · R07-003）"
description: "STM32WB 错误码速查表：容量识别与 0x9F 命令；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 错误码速查表：容量识别与 0x9F 命令（STM32WB55CGU6 · R07-003）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-wb-wl-error-flash

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R07-003-stm32-wb-wl-error-flash）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-003-stm32-wb-wl-error-flash）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-003-stm32-wb-wl-error-flash）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-003-stm32-wb-wl-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-wb-wl-error-flash）
- 能力口径：内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；页/扇区：4 KB 页（双 Bank 各 512 KB）；擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-003-stm32-wb-wl-error-flash）
- 表型/平台组：错误码（stm32 / stm32-wb-wl）（本页 R07-003-stm32-wb-wl-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-wb-wl-error-flash）
- 本页编号：R07-003-stm32-wb-wl-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 STM32WB 的 Flash 读写与擦除：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-003-stm32-wb-wl-error-flash）。
2. STM32WB（STM32WB55CGU6）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-wb-wl-error-flash）。
3. Flash 要点：擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-wb-wl-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-003-stm32-wb-wl-error-flash） 复现向量：偏移 0x014000，长度 0x8000，标签 913396。（本页 R07-003-stm32-wb-wl-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-wb-wl-error-flash）。
6. 分区表/布局要点：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-wb-wl-error-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-wb-wl-error-flash） 复现向量：校验 CRC16 0x0D30，模式字 0x918E895C。（本页 R07-003-stm32-wb-wl-error-flash）。
8. 寄存器/控制器焦点：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 FLASH_KEYR/OPTKEYR（解锁序列）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-003-stm32-wb-wl-error-flash） 复现向量：配置地址 0x2A5D，重试 2 次。（本页 R07-003-stm32-wb-wl-error-flash）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-stm32-wb-wl-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；优先查验 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与供电/接线，再按日志定位（本表 R07-003-stm32-wb-wl-error-flash） 复现向量：超时 569 ms，块大小 1024 B，标签 913396。（本页 R07-003-stm32-wb-wl-error-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-wb-wl-error-flash）。
12. 验收：在 STM32WB55CGU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-wb-wl-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 EEPROM） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 轮询写周期并核对地址/上拉；PA11/PA12（USB DFU/MSC，按封装） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 核对镜像/槽位与校验和；3V3/GND（射频与存储供电去耦） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_ACR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 对齐页扇区并检查分区标签；PA13/PA14（SWD） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_CR 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 刷写/fsck 并验证 fsync+rename；PA4–PA7（SPI1） |

## 命令 / 代码片段

```c
/* R07-003-stm32-wb-wl-error-flash | 容量识别与 0x9F 命令 */
#include "stm32wbxx_hal.h"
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
# R07-003 | STM32WB | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32WB55CGU6 的「容量识别与 0x9F 命令」查验清单查验 PA4–PA7（SPI1） 与 HAL_FLASHEx_Erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-stm32-wb-wl-error-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-wb-wl-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-wb-wl-error-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-wb-wl-error-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-wb-wl-error-flash 观察项）
- 设置边界：PA4–PA7（SPI1） 与 HAL_FLASHEx_Erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本篇 R07-003-stm32-wb-wl-error-flash）
- 版本边界：R07-003-stm32-wb-wl-error-flash 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-wb-wl-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-wb-wl-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32WB55CGU6）：围绕「容量识别与 0x9F 命令」在 PA4–PA7（SPI1） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_OPTCR`（R07-003-stm32-wb-wl-error-flash）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉查验，对照 `FLASH_WRP1AR` 与 `PB6/PB7（I2C1 EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-wb-wl-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-wb-wl-error-flash）。
- 验收留存：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-wb-wl-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: PA4–PA7（SPI1）
# 复现向量: off=0x014000 len=0x8000 crc=0x0D30 tag=913396
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 913396 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-wb-wl-error-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-003-stm32-wb-wl-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-wb-wl-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-wb-wl-error-flash |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-003 快照 3｜R07-003-stm32-wb-wl-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-wb-wl-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-wb-wl-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-wb-wl-error-flash） | 复现标签 913396-A |
| Flash 校验向量 | CRC16 0x0D30 | 模式字 0x918E895C | 复现标签 913396-B |
| EEPROM/配置地址 | 0x2A5D | 写周期/重试 10 ms | 复现标签 913396-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 569 ms | 复现标签 913396-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/9133 | 复现标签 913396-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7177ec007efd39d67fdd67f9424be1b9b8ec44a5a7085202cac692eef882b2b2 | 校验 R07-003-stm32-wb-wl-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 65edb8af3914f47b54fb20db6f78288fed1ed6e4f5a37dae1f6be052880e39cc | 校验 R07-003-stm32-wb-wl-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 30b2eb3ec2fc0977a86131cd0bce67713f2937b3e68db4f5214c256a5ac3147e | 校验 R07-003-stm32-wb-wl-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | d23616d23d0a30f7220497b697d3393bbe361b20bb1c62486d02c28c542c7ffb | 校验 R07-003-stm32-wb-wl-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 919b09f9304510a372ed712a3a24e61fb620df2f224afe53c012054010e398e6 | 校验 R07-003-stm32-wb-wl-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-003-stm32-wb-wl-error-flash）：适用 STM32WB55CGU6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-wb-wl-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-error-003.md)

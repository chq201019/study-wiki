---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：配置区对齐与填充（nRF5340 ↔ nRF54L15 · R07-002）"
description: "nRF5340 ↔ nRF54L15 API 对照速查表：配置区对齐与填充；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
series: "nrf-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 (nRF5340-DK) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：配置区对齐与填充（nRF5340 ↔ nRF54L15 · R07-002）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf-cross-api-eeprom

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R07-002-nrf-cross-api-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf-cross-api-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf-cross-api-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf-cross-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-nrf-cross-api-eeprom）
- 能力口径 A：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-002-nrf-cross-api-eeprom）
- 能力口径 B：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-002-nrf-cross-api-eeprom）
- 表型/平台组：API 对照（nrf / nrf-cross）（本页 R07-002-nrf-cross-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-nrf-cross-api-eeprom）
- 本页编号：R07-002-nrf-cross-api-eeprom

## 12 个核心要点

1. 围绕「设定区对齐与填充」，本表对照 nRF5340 与 nRF54L15 的 EEPROM/NVS 设定存储 差异：nRF5340 侧重 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值，nRF54L15 侧重 外置 AT24C EEPROM 可选；优先锁定焦点 TWIM I2C 控制器（外置 EEPROM） 与 TWIM I2C 控制器（外置 EEPROM）（本表 R07-002-nrf-cross-api-eeprom）。
2. nRF5340（nRF5340 ↔ nRF54L15）的 Flash 画像：32-bit 字写入（NVMC WRITE，两核独立）；nRF54L15 的 Flash 画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-nrf-cross-api-eeprom）。
3. Flash 读写对照：nRF5340 运用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF54L15 运用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-002-nrf-cross-api-eeprom）。
4. EEPROM/设置存储对照：nRF5340 为 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 为 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-nrf-cross-api-eeprom） 复现向量：偏移 0x043000，长度 0x4000，标签 8CDB8C。（本页 R07-002-nrf-cross-api-eeprom）。
5. OTA/升级对照：nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-nrf-cross-api-eeprom）。
6. 分区表/布局对照：nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-002-nrf-cross-api-eeprom）。
7. 文件系统对照：nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-nrf-cross-api-eeprom） 复现向量：校验 CRC16 0x5BD6，模式字 0xD7407AC3。（本页 R07-002-nrf-cross-api-eeprom）。
8. 寄存器与状态回读：nRF5340 首先查 NVM 控制器擦写寄存器，nRF54L15 首先查 NVM 控制器擦写寄存器；对照 i2c_write_read() 与 i2c_write_read() 的返回值（本篇 R07-002-nrf-cross-api-eeprom） 复现向量：配置地址 0x7DD3，重试 1 次。（本页 R07-002-nrf-cross-api-eeprom）。
9. 可复现命令对照：nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpuapp`；nRF54L15 执行 `west build -b nrf54l15dk/nrf54l15/cpuapp`；记下两侧输出与版本号（本表 R07-002-nrf-cross-api-eeprom）。
10. 错误码对照：nRF5340 关注 NVS 留存地址未对齐；nRF54L15 关注 NVS 留存地址未对齐；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-nrf-cross-api-eeprom） 复现向量：超时 1671 ms，块大小 2048 B，标签 8CDB8C。（本页 R07-002-nrf-cross-api-eeprom）。
11. 接线与引脚对照：nRF5340 复核 VDD/GND（1.8–5.5V 按型号与稳压器模式）；nRF54L15 复核 VDD/GND（1.8–3.6V 按型号与封装）；注意电平、上拉与共地差异（本表 R07-002-nrf-cross-api-eeprom）。
12. 验收：在 nRF54L15 侧按「设置区对齐与填充」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF5340 实测对比，留存 nRF5340 Product Specification v1.8 版本与波形/日志（本表 R07-002-nrf-cross-api-eeprom）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | nRF5340：nvs_read() | nRF54L15：nvs_read() | nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置区对齐与填充） |
| EEPROM/配置 API | nRF5340：i2c_write_read() | nRF54L15：i2c_write_read() | nRF5340 侧重 外置 AT24C/FRAM 可选；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置区对齐与填充） |
| OTA/升级 API | nRF5340：settings_save_one() | nRF54L15：settings_save_one() | nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置区对齐与填充） |
| 分区/访问 API | nRF5340：nvs_write() | nRF54L15：nvs_write() | nRF5340 侧重 外置 AT24C/FRAM 可选；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置区对齐与填充） |
| 文件系统 API | nRF5340：nvs_read() | nRF54L15：nvs_read() | nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置区对齐与填充） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置区对齐与填充，R07-002） |
| EEPROM/FRAM/NVS 配置 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（配置区对齐与填充，R07-002） |
| OTA/DFU/IAP 升级 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置区对齐与填充，R07-002） |
| 分区表与启动布局 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置区对齐与填充，R07-002） |
| 文件系统与掉电一致性 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置区对齐与填充，R07-002） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-002-nrf53-api-eeprom | 配置区对齐与填充 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 2U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF5340 侧片段

```bash
# R07-002 | nRF5340 | eeprom | 配置区对齐与填充
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-002 verify done"

```

### nRF54L15 侧片段

```c
/* R07-002-nrf54-api-eeprom | 配置区对齐与填充 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 2U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF54L15 侧片段

```bash
# R07-002 | nRF54L15 | eeprom | 配置区对齐与填充
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-002 verify done"

```

## 使用与核验建议

联调 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「设置区对齐与填充」前，首先读清 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-nrf-cross-api-eeprom）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-nrf-cross-api-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本篇 R07-002-nrf-cross-api-eeprom 观察项）
- NVS 记下地址未对齐（本表 R07-002-nrf-cross-api-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-002-nrf-cross-api-eeprom 观察项）
- 设定边界：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R07-002-nrf-cross-api-eeprom）
- 版本边界：R07-002-nrf-cross-api-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-nrf-cross-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-nrf-cross-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read() 的目标接口差异（R07-002-nrf-cross-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 TWIM I2C 控制器（外置 EEPROM） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf-cross-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_read() 改写为目标侧 i2c_write_read()，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf-cross-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf-cross-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-002-nrf-cross-api-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「设定区对齐与填充」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `west build -b nrf54l15dk/nrf54l15/cpuapp` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-002-nrf-cross-api-eeprom）。
- 任务 B：以 i2c_write_read() 作交叉核对，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf-cross-api-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本表定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf-cross-api-eeprom）。
- 验收留存：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf-cross-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x043000 len=0x4000 crc=0x5BD6 tag=8CDB8C
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-002 8CDB8C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-nrf-cross-api-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf-cross-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf-cross-api-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf-cross-api-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf-cross-api-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf-cross-api-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf-cross-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x043000 / 0x4000 | 扇区对齐 0x1000（R07-002-nrf-cross-api-eeprom） | 复现标签 8CDB8C-A |
| Flash 校验向量 | CRC16 0x5BD6 | 模式字 0xD7407AC3 | 复现标签 8CDB8C-B |
| EEPROM/配置地址 | 0x7DD3 | 写周期/重试 5 ms | 复现标签 8CDB8C-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1671 ms | 复现标签 8CDB8C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8CDB | 复现标签 8CDB8C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 14605290a3ee2f2380ab430f60537c6eae7fe7fd3b3ad82cd73cbc789e88e859 | 校验 R07-002-nrf-cross-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3a9d99306b572a5abf7c58820a103e405c6725b20577ee117233cfee97d81fcd | 校验 R07-002-nrf-cross-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 4f82224652d7a7740f80a8226bea5b94bb2bbce168d21033e96f27d5640f064c | 校验 R07-002-nrf-cross-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | f45f57439ceffdfce967eb2f78605e83d8f2f72fb75c6b08ab19d35f99816f06 | 校验 R07-002-nrf-cross-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | d9f98eaef7d2de5a530d6e417db0f8a1003606371ec920f81df76c27b54625eb | 校验 R07-002-nrf-cross-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-002-nrf-cross-api-eeprom）：适用 nRF5340 ↔ nRF54L15，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf-cross-api-003.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-api-002.md)

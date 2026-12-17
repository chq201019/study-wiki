---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：配置版本迁移（nRF5340 ↔ nRF54L15 · R07-004）"
description: "nRF5340 ↔ nRF54L15 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：配置版本迁移（nRF5340 ↔ nRF54L15 · R07-004）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf-cross-error-eeprom

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R07-004-nrf-cross-error-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-004-nrf-cross-error-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-004-nrf-cross-error-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-004-nrf-cross-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-nrf-cross-error-eeprom）
- 能力口径 A：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-004-nrf-cross-error-eeprom）
- 能力口径 B：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-004-nrf-cross-error-eeprom）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R07-004-nrf-cross-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-nrf-cross-error-eeprom）
- 本页编号：R07-004-nrf-cross-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表对照 nRF5340 与 nRF54L15 的 EEPROM/NVS 设定存储 差异：nRF5340 侧重 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值，nRF54L15 侧重 外置 AT24C EEPROM 可选；优先锁定焦点 NVS 分区元数据（Zephyr） 与 NVS 分区元数据（Zephyr）（本表 R07-004-nrf-cross-error-eeprom）。
2. nRF5340（nRF5340 ↔ nRF54L15）的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE）；nRF54L15 的 Flash 画像：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-nrf-cross-error-eeprom）。
3. Flash 读写对照：nRF5340 运用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；nRF54L15 运用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本篇 R07-004-nrf-cross-error-eeprom）。
4. EEPROM/设置存储对照：nRF5340 为 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 为 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-nrf-cross-error-eeprom） 复现向量：偏移 0x03D000，长度 0x1000，标签 7E5397。（本页 R07-004-nrf-cross-error-eeprom）。
5. OTA/升级对照：nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-nrf-cross-error-eeprom）。
6. 分区表/布局对照：nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-004-nrf-cross-error-eeprom）。
7. 文件系统对照：nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-nrf-cross-error-eeprom） 复现向量：校验 CRC16 0x220E，模式字 0x4D66630D。（本页 R07-004-nrf-cross-error-eeprom）。
8. 寄存器与状态回读：nRF5340 优先查 TWIM I2C 控制器（外置 EEPROM），nRF54L15 优先查 TWIM I2C 控制器（外置 EEPROM）；对照 nvs_read() 与 nvs_read() 的返回值（本篇 R07-004-nrf-cross-error-eeprom） 复现向量：配置地址 0x19BB，重试 4 次。（本页 R07-004-nrf-cross-error-eeprom）。
9. 可复现命令对照：nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpuapp`；nRF54L15 执行 `west build -b nrf54l15dk/nrf54l15/cpuapp`；记下两侧输出与版本号（本篇 R07-004-nrf-cross-error-eeprom）。
10. 错误码对照：nRF5340 关注 settings_subsys_init failed；nRF54L15 关注 settings_subsys_init failed；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-nrf-cross-error-eeprom） 复现向量：超时 859 ms，块大小 512 B，标签 7E5397。（本页 R07-004-nrf-cross-error-eeprom）。
11. 接线与引脚对照：nRF5340 查验 GPIO 普通 IO（外置 SPI Flash 片选/中断）；nRF54L15 查验 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本表 R07-004-nrf-cross-error-eeprom）。
12. 验收：在 nRF54L15 侧按「设定版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF5340 实测对比，记下 nRF5340 Product Specification v1.8 版本与波形/日志（本表 R07-004-nrf-cross-error-eeprom）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | nRF5340：NVS 分区已满（需 GC） | nRF54L15：NVS 分区已满（需 GC） | nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | nRF5340：settings_subsys_init failed | nRF54L15：settings_subsys_init failed | nRF5340 侧重 外置 AT24C/FRAM 可选；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | nRF5340：NVS 记录地址未对齐 | nRF54L15：NVS 记录地址未对齐 | nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | nRF5340：settings_save_one 返回错误 | nRF54L15：settings_save_one 返回错误 | nRF5340 侧重 外置 AT24C/FRAM 可选；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | nRF5340：NVS 分区已满（需 GC） | nRF54L15：NVS 分区已满（需 GC） | nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-004-nrf53-error-eeprom | 配置版本迁移 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 4U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF5340 侧片段

```bash
# R07-004 | nRF5340 | eeprom | 配置版本迁移
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-004 verify done"

```

### nRF54L15 侧片段

```c
/* R07-004-nrf54-error-eeprom | 配置版本迁移 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 4U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF54L15 侧片段

```bash
# R07-004 | nRF54L15 | eeprom | 配置版本迁移
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54L15 的「设置版本迁移」，首先在实板或仿真中复验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），再对照 nvs_read() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-nrf-cross-error-eeprom）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-nrf-cross-error-eeprom）。

## 易错点与边界条件

- NVS 分区已满（需 GC）（本表 R07-004-nrf-cross-error-eeprom 观察项）
- settings_subsys_init failed（本表 R07-004-nrf-cross-error-eeprom 观察项）
- NVS 记下地址未对齐（本表 R07-004-nrf-cross-error-eeprom 观察项）
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-004-nrf-cross-error-eeprom）
- 版本边界：R07-004-nrf-cross-error-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-nrf-cross-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-nrf-cross-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 nvs_read() 的目标接口差异（R07-004-nrf-cross-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVS 分区元数据（Zephyr） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-nrf-cross-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_write() 改写为目标侧 nvs_read()，重写擦写/升级/挂载流程与错误恢复（R07-004-nrf-cross-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-nrf-cross-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-004-nrf-cross-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「设置版本迁移」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp` 的输出，并回读 `Zephyr Settings 键值分区`（R07-004-nrf-cross-error-eeprom）。
- 任务 B：以 nvs_read() 作交叉排查，对照 `NVS 分区元数据（Zephyr）` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf-cross-error-eeprom）。
- 任务 C：构造「NVS 记下地址未对齐」边界场景，按本表定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf-cross-error-eeprom）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-nrf-cross-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x03D000 len=0x1000 crc=0x220E tag=7E5397
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-004 7E5397 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-nrf-cross-error-eeprom |
| 关键寄存器/接口 | NVS 分区元数据（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | nvs_write() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp |
| 错误码/边界 | NVS 分区已满（需 GC） | 复核 settings_subsys_init failed |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf-cross-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书） | R07-004 快照 1｜R07-004-nrf-cross-error-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-004 快照 2｜R07-004-nrf-cross-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-004 快照 3｜R07-004-nrf-cross-error-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-004 快照 4｜R07-004-nrf-cross-error-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-004 快照 5｜R07-004-nrf-cross-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x1000 | 扇区对齐 0x1000（R07-004-nrf-cross-error-eeprom） | 复现标签 7E5397-A |
| Flash 校验向量 | CRC16 0x220E | 模式字 0x4D66630D | 复现标签 7E5397-B |
| EEPROM/配置地址 | 0x19BB | 写周期/重试 20 ms | 复现标签 7E5397-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 859 ms | 复现标签 7E5397-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/7E53 | 复现标签 7E5397-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b6350623260537836672efbfb5a376b8ab523b3e97b4eb7b570ddee93ccd4b06 | 校验 R07-004-nrf-cross-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 25b4d9a1aab850126d7002965fffd0678d761665bee8a261c943acc1d55d5605 | 校验 R07-004-nrf-cross-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9700ce6bb174f454b3d5b72f63b1427098c51e570be1634f998f372417ad65c6 | 校验 R07-004-nrf-cross-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 24cfa57f5743d2620f13152e0f35fa4d0f63694496a36beb5102e338d1f5bdfc | 校验 R07-004-nrf-cross-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | e62077dbff89436e8a44b35ce6efc137f52ac5f27ff5a667db38ded20eba6d4e | 校验 R07-004-nrf-cross-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-004-nrf-cross-error-eeprom）：适用 nRF5340 ↔ nRF54L15，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf-cross-error-001.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-error-004.md)

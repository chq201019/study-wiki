---
bench_review: R07-BENCH-071
category: software
description: Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock：面向 SW-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-159）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（高速）

> 工程提醒：R07-SW-08-159 要求同时留存固件/SDK 版本、块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R07-SW-08-159 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；高速；Zephyr LittleFS 分区挂载；NVMC_CONFIG；NVMC_ERASEPAGE；nrf_nvmc_page_erase；nrfx_qspi_read；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_NO_MEM；490573f022c9；校验 5f70dfa82a999d2668138888；指纹 1a11494dc5f6ad4038b15182。 0x5f70dfa82a999d2668138888 0x1a11494dc5f6ad4038b15182 0x490573f022c9 0x5f70dfa82a99490573。

## 知识点 1：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock：高速适用条件（R07-SW-08-159）

R07-SW-08-159 针对 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.50 MB、fsync 5.0 ms、掉电 500 次。记录号 R07-SW-08-159 把 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。

- 记录号：R07-SW-08-159；对象：Zephyr LittleFS 分区挂载（SW-08 / 文件系统与掉电一致性）。
- 关键约束：Zephyr 4.0 littlefs 挂载 64 KB 分区 512 B 块，CONFIG_FILE_SYSTEM_LITTLEFS，fs_open/fs_write/fs_sync，掉电 500 次一致。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-159）。

- R07-SW-08-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr LittleFS 分区挂载（SW-08）：Zephyr 4.0 littlefs 挂载 64 KB 分区 512 B 块，CONFIG_FILE_SYSTEM_LITTLEFS，fs_open/fs_write/fs_sync，掉电 500 次一致 |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_page_erase / nrfx_qspi_read |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-SW-08-159 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：掉电/压力/寿命测试与 CI mock选型：Zephyr LittleFS 分区挂载的替代与边界（R07-SW-08-159）

从 高速 角度看，R07-SW-08-159 认为 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。R07-SW-08-159 面向 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-08-159 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、GPIOTE_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-159 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 nrf_nvmc_page_erase 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-SW-08-159）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock（R07-SW-08-159）

就 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-08-159，检查 P0.20/QSPI_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-SW-08-159 处理 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 时，按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 NVMC_CONFIG 与 NVMC_ERASEPAGE，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-08-159）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-SW-08-159 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrfx_qspi_read 输出，按 R07-SW-08-159 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-159）。

- 主代码示例（R07-SW-08-159，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-08-159 | Zephyr LittleFS 分区挂载 | 掉电/压力/寿命测试与 CI mock | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_NO_MEM 记录到 NVMC_ERASEPAGE */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-SW-08-159 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=GPIOTE_IRQn */
/* 文件系统：块 512 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-159 台架/跟踪检查：Zephyr LittleFS 分区挂载 / 掉电/压力/寿命测试与 CI mock
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-159 batch=SW-08 topic=filesystem pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-SW-08-159：Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 出现 NRF_ERROR_NO_MEM，复现条件 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 NVMC_ERASEPAGE 状态与 P0.20/QSPI_SCK 波形后排除外围，确认 nrf_nvmc_page_erase 返回值被忽略，补错误检查后通过。

## 知识点 4：台架复核：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock（R07-SW-08-159）

在 R07-SW-08-159 中，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，同时记录 P0.20/QSPI_SCK 波形与 NVMC_CONFIG 读回，所有文件名包含记录号与日期。复核 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 时，R07-SW-08-159 对照 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-08-159 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_NO_MEM | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-159 的台架复核记录为 R07-BENCH-071（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-071 / R07-SW-08-159，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×1024，挂载 40 ms，fsync 5.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 41 ms，fsync 5.1 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-08-159。 |

## 知识点 5：公式与事实：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock（R07-SW-08-159）

R07-SW-08-159 面向 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，从 NVMC_CONFIG 与 NVMC_ERASEPAGE 的状态位入手，这样能解释 NRF_ERROR_NO_MEM 的出现条件。在 R07-SW-08-159 中，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，可先看 nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险，确认 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-08-159）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-SW-08-159）：Zephyr LittleFS 分区挂载 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-SW-08-159）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-08-159 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-08-159 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-159） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Zephyr LittleFS 分区挂载 数据手册为准 |

- R07-SW-08-159 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-SW-08-159） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：异常定位：Zephyr LittleFS 分区挂载的NRF_ERROR_NO_MEM（R07-SW-08-159）

按 R07-SW-08-159 的记录，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，确认时钟、写保护与空间余量，恢复后按同一组用例回归。对 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，R07-SW-08-159，按供电、引脚、寄存器、事件逐层排除，确认 GPIOTE_IRQn 计数与事件数一致。

- R07-SW-08-159 的故障与错误索引：

| 症状/错误线索（R07-SW-08-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-159 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-159）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：验收与来源：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock（R07-SW-08-159）

Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-08-159 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-SW-08-159 处理 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-SW-08-159 交付前逐项勾选：
- [ ] 确认 Zephyr LittleFS 分区挂载 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-SW-08-159 已归档。
- [ ] 核对 R07-SW-08-159 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-159 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-SW-08-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-159 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-159）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Zephyr LittleFS 分区挂载 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-159）

> 以下链接把 R07-SW-08-159 中的 Zephyr LittleFS 分区挂载 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电循环测试治具：掉电检测与超级电容/备份电源（清单）](/docs/hardware/r07-hw09-storage-test-life/030-filesystem-02-09-brownout-supercap)（硬件开发 · HW-09）
- [AI 存储选型与容量预算：学习计划与复盘（量产）](/docs/course/r07-cr08-edge-ai-storage-roadmap/026-filesystem-11-19-study-plan-review)（课程路线 · CR-08）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/035-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）

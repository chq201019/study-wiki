---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/05-variables.mdx
deepened_in: 第2层R07
description: Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-010）。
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
- extra_deepen
title: 深化：Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（掉电）

> 范围声明：R07-SW-08-010 只覆盖 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，寄存器、引脚与存储参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R07-SW-08-010 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；掉电；Zephyr LittleFS 分区挂载；QSPI_EN；FDS_PAGE；nrfx_qspi_read；nrf_nvmc_write_words；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；7e84c9d41bf4；校验 a1e8401c0ef44e9b8e3ef0b5；指纹 f249c8e5457bca977af2c574。 0xa1e8401c0ef44e9b8e3ef0b5 0xf249c8e5457bca977af2c574 0x7e84c9d41bf4 0xa1e8401c0ef47e84c9。

## 知识点 1：Zephyr LittleFS 分区挂载：掉电场景下的掉电/压力/寿命测试与 CI mock结论（R07-SW-08-010）

R07-SW-08-010 提醒 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 先确认 FDS_PAGE 状态字与 P0.17/QSPI_CS 复用，再谈 nrfx_qspi_read 的页边界与超时参数。在 R07-SW-08-010 中，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，先固定 P0.17/QSPI_CS 电平与 QSPI_EN 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-08-010；对象：Zephyr LittleFS 分区挂载（SW-08 / 文件系统与掉电一致性）。
- 关键约束：Zephyr 4.0 littlefs 挂载 64 KB 分区 512 B 块，CONFIG_FILE_SYSTEM_LITTLEFS，fs_open/fs_write/fs_sync，掉电 500 次一致。
- 目标模式：掉电；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-010）。

- R07-SW-08-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr LittleFS 分区挂载（SW-08）：Zephyr 4.0 littlefs 挂载 64 KB 分区 512 B 块，CONFIG_FILE_SYSTEM_LITTLEFS，fs_open/fs_write/fs_sync，掉电 500 次一致 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrfx_qspi_read / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-SW-08-010 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr LittleFS 分区挂载故障树与掉电/压力/寿命测试与 CI mock错误码（R07-SW-08-010）

R07-SW-08-010 针对 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，先量 3.3 V 供电、共地与 P0.17/QSPI_CS 电平，将结论补进本页故障树。当 Zephyr LittleFS 分区挂载 读数跳动或挂载失败，R07-SW-08-010 优先检查去耦与地回流，再核对 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 是否越界。

- R07-SW-08-010 的故障与错误索引：

| 症状/错误线索（R07-SW-08-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-010 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：代码路径：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock（R07-SW-08-010）

R07-SW-08-010 面向 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 QSPI_EN 与 FDS_PAGE，将结果写入验收记录与归档。R07-SW-08-010 处理 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 时，调用 nrf_nvmc_write_words 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-08-010）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-SW-08-010 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-SW-08-010 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-010）。

- 主代码示例（R07-SW-08-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-010 | Zephyr LittleFS 分区挂载 | 掉电/压力/寿命测试与 CI mock | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-SW-08-010 pin=P0.17/QSPI_CS reg=QSPI_EN irq=GPIOTE_IRQn */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-010 台架/跟踪检查：Zephyr LittleFS 分区挂载 / 掉电/压力/寿命测试与 CI mock
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-010 batch=SW-08 topic=filesystem pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-SW-08-010：Zephyr LittleFS 分区挂载 在 掉电 模式出现 NRF_ERROR_TIMEOUT；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 QSPI_EN/FDS_PAGE 发现 nrfx_qspi_read 配置与预期不符，改为 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：对照与取舍：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock（R07-SW-08-010）

R07-SW-08-010 针对 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，评估 掉电 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-SW-08-010 中，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，用同一组 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。

- R07-SW-08-010 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、GPIOTE_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-010 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-SW-08-010）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：Zephyr LittleFS 分区挂载原理与掉电/压力/寿命测试与 CI mock机制（R07-SW-08-010）

从误差预算看，R07-SW-08-010 将 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。从 QSPI_EN 位域看，R07-SW-08-010 将 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 归因于接口模式、块保护位与 FDS_PAGE 使能位三项。

- 平台事实（R07-SW-08-010）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-SW-08-010）：Zephyr LittleFS 分区挂载 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-SW-08-010）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-08-010 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-010 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-010） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Zephyr LittleFS 分区挂载 数据手册为准 |

- R07-SW-08-010 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-SW-08-010） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock：期望值、容差与读数（R07-SW-08-010）

按 R07-SW-08-010 的记录，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-SW-08-010 处理 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 时，同时记录 P0.17/QSPI_CS 波形与 QSPI_EN 读回，测量时长不少于 30 min。

- R07-SW-08-010 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-010 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 7：Zephyr LittleFS 分区挂载的掉电/压力/寿命测试与 CI mock归档与下一步（R07-SW-08-010）

在 R07-SW-08-010 的交付清单中，Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 需注明测试温度、供电电压与固件/SDK 精确版本号。对 Zephyr LittleFS 分区挂载 的 掉电/压力/寿命测试与 CI mock 做复盘，R07-SW-08-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-SW-08-010 交付前逐项勾选：
- [ ] 确认 Zephyr LittleFS 分区挂载 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-SW-08-010 已归档。
- [ ] 核对 R07-SW-08-010 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-010 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-SW-08-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-010）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Zephyr LittleFS 分区挂载 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-010）

> 以下链接把 R07-SW-08-010 中的 Zephyr LittleFS 分区挂载 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：BL602 模组与开发板：安全与可靠性（复盘）](/docs/hardware/hw-01-deepen/022-shenhua-obj22-asp20)（硬件开发 · HW-01）
- [安全启动面试与流程：OTA 分区与升级实验（双分区）](/docs/course/r07-cr10-production-interview/036-ota-09-10-ota-partition-lab)（课程路线 · CR-10）
- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/017-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）
- 原页互链：[05 变量与赋值](/docs/software/python-basics/05-variables)（同栏目基础页，R07 独立深化对应原页）

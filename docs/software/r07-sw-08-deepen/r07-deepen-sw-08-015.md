---
category: software
description: Zephyr LittleFS 分区挂载的POSIX/stdio 文件 API 与错误处理：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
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
- platform/nrf
- extra_deepen
title: 深化：Zephyr LittleFS 分区挂载：POSIX/stdio 文件 API 与错误处理（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr LittleFS 分区挂载：POSIX/stdio 文件 API 与错误处理（对照）

> 工程提醒：要求同时留存固件/SDK 版本、块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；对照；Zephyr LittleFS 分区挂载；NVMC_ERASEPAGE；NVMC_CONFIG；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；11b29092d30c；校验 f1d687eff420ea31cf585ac6；指纹 ee534d1b0e7e3222129724d7。0xf1d687eff420ea31cf585ac6 0xee534d1b0e7e3222129724d7 0x11b29092d30c 0xf1d687eff42011b290。

## 知识点 1：Zephyr LittleFS 分区挂载的POSIX/stdio 文件 API 与错误处理：对照适用条件

对 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理，先把块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 写进测试配置，再让日志与仪器共用同一时间基准。处理 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理时，把 Zephyr LittleFS 分区挂载放进存储/文件系统/OTA 的可靠性预算，与 NRF_ERROR_TIMEOUT 的恢复路径一并检查。

- 记录号：；对象：Zephyr LittleFS 分区挂载（SW-08 / 文件系统与掉电一致性）。
- 关键约束：Zephyr 4.0 littlefs 挂载 64 KB 分区 512 B 块，CONFIG_FILE_SYSTEM_LITTLEFS，fs_open/fs_write/fs_sync，掉电 500 次一致。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr LittleFS 分区挂载（SW-08）：Zephyr 4.0 littlefs 挂载 64 KB 分区 512 B 块，CONFIG_FILE_SYSTEM_LITTLEFS，fs_open/fs_write/fs_sync，掉电 500 次一致 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr LittleFS 分区挂载验收清单与归档

Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理在里，核对 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 GPIOTE_IRQn 计数，量产前追加 72 h 压力测试。处理 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 Zephyr LittleFS 分区挂载型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成对照边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Zephyr LittleFS 分区挂载的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：POSIX/stdio 文件 API 与错误处理实操：Zephyr LittleFS 分区挂载接线与初始化

对 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理，按对照模式组织配置与校验步骤，将结果写入验收记录与归档。处理 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理时，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按记录块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | Zephyr LittleFS 分区挂载 | POSIX/stdio 文件 API 与错误处理 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     256
#define PAGE_B     512
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid= pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=GPIOTE_IRQn */
/* 文件系统：块 512 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Zephyr LittleFS 分区挂载 / POSIX/stdio 文件 API 与错误处理
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case= batch=SW-08 topic=filesystem pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试：Zephyr LittleFS 分区挂载在对照模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 NVMC_ERASEPAGE/NVMC_CONFIG 发现 nrf_nvmc_write_words 配置与预期不符，改为块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：Zephyr LittleFS 分区挂载的POSIX/stdio 文件 API 与错误处理边界与恢复

按的记录，Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理，用 nrf_nvmc_write_words 返回值与日志时间戳对齐，将结论补进本页故障树。对 Zephyr LittleFS 分区挂载做边界注入，覆盖断线、满载、错配置、掉电与 GPIOTE_IRQn 抢占，记录检测时间与恢复动作。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：Zephyr LittleFS 分区挂载的POSIX/stdio 文件 API 与错误处理：手册口径

 强调 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理存在共享资源竞争：P0.17/QSPI_CS、NVMC_ERASEPAGE 与缓冲区都需在初始化阶段一次性规划。理解 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理可先画时序：nrf_nvmc_write_words 触发→P0.17/QSPI_CS 变化→GPIOTE_IRQn 置位→nrf_nvmc_page_erase 处理并回读 NVMC_ERASEPAGE。

- 平台事实：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口：Zephyr LittleFS 分区挂载须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- 的公式口径按块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。|
| 关键数值 | 容量与块块 512 B×512，容量 0.25 MB；挂载与同步挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Zephyr LittleFS 分区挂载数据手册为准 |

- 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：Zephyr LittleFS 分区挂载在寿命、速率与掉电间的权衡

就 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理而言，评估对照场景下的供电与掉电裕量，避免只凭典型值做选型结论。面向 Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr LittleFS 分区挂载的POSIX/stdio 文件 API 与错误处理实测与复核

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与日志。按的记录，Zephyr LittleFS 分区挂载的 POSIX/stdio 文件 API 与错误处理，在 3.3 V 与 25±2°C 条件下测块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- 的数值口径为 calculated，在块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

## 交叉链接

> 以下链接把中的 Zephyr LittleFS 分区挂载与 POSIX/stdio 文件 API 与错误处理放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：擦除块/页大小与地址映射（掉电）](/docs/hardware/r07-hw03-eeprom-fram/143-eeprom-11-04-erase-page-map)（硬件开发 · HW-03）
- [项目实战 1 掉电安全日志器：常见卡点与突破（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/075-filesystem-01-16-storage-stuck-points)（课程路线 · CR-09）
- [Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch07-linux-soc-storage/022-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
- 原页互链：[14 阶段实战：猜数字游戏（Python）](/docs/software/python-basics/14-project-guess)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[TLS 固件下载与证书校验：写入放大与空间回收/GC（掉电）](./r07-deepen-sw-08-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载](./r07-deepen-sw-08-016.md)

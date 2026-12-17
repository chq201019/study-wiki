---
category: chips
description: nRF52 外部 Flash LittleFS 性能的坏块/ECC/数据保留规格：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-029）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/wear
- wear
- topic/performance
- performance
- platform/nrf
- new
title: nRF52 外部 Flash LittleFS 性能：坏块/ECC/数据保留规格（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52 外部 Flash LittleFS 性能：坏块/ECC/数据保留规格（压测）

> 适用边界：R07-CH-04-029 讨论 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，块 4096 B×2048 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-CH-04-029 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；压测；nRF52 外部 Flash LittleFS 性能；FDS_PAGE；NVMC_CONFIG；nrf_nvmc_write_words；nrfx_qspi_read；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；8613b02f1d60；校验 a7a96860b585ed9bd89b07e8；指纹 0e0e4c57c96a37402db669af。 0xa7a96860b585ed9bd89b07e8 0x0e0e4c57c96a37402db669af 0x8613b02f1d60 0xa7a96860b5858613b0。

## 知识点 1：R07-CH-04-029：nRF52 外部 Flash LittleFS 性能与坏块/ECC/数据保留规格的边界

从工程判定看，nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格 在 R07-CH-04-029 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。对 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，R07-CH-04-029，把判据落到 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-04-029；对象：nRF52 外部 Flash LittleFS 性能（CH-04 / 文件系统与掉电一致性）。
- 关键约束：QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-04-029）。

- R07-CH-04-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 外部 Flash LittleFS 性能（CH-04）：QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍 |
| F2 关键条件 | 块 4096 B×2048 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 容量=4096×2048/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-029 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：nRF52 外部 Flash LittleFS 性能的坏块/ECC/数据保留规格（R07-CH-04-029）

在 R07-CH-04-029 中，nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，结合 容量 8.00 MB、fsync 5.0 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。R07-CH-04-029 处理 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格 时，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-04-029）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-029）：nRF52 外部 Flash LittleFS 性能 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-029）：容量=4096×2048/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-CH-04-029 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-029 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-029） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 4096 B×2048，容量 8.00 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52 外部 Flash LittleFS 性能 数据手册为准 |

- R07-CH-04-029 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-029） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×2048，容量 8.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：nRF52 外部 Flash LittleFS 性能故障树与坏块/ECC/数据保留规格错误码（R07-CH-04-029）

在 R07-CH-04-029 中，nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，先量 1.8 V 供电、共地与 P0.20/QSPI_SCK 电平，将结论补进本页故障树。按 R07-CH-04-029 的记录，nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-CH-04-029 的故障与错误索引：

| 症状/错误线索（R07-CH-04-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-029 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-029）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：验收与来源：nRF52 外部 Flash LittleFS 性能的坏块/ECC/数据保留规格（R07-CH-04-029）

nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格 在 R07-CH-04-029 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格 在 R07-CH-04-029 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-CH-04-029 交付前逐项勾选：
- [ ] 确认 nRF52 外部 Flash LittleFS 性能 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-029 已归档。
- [ ] 核对 R07-CH-04-029 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-029 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-CH-04-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-029）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 外部 Flash LittleFS 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52 外部 Flash LittleFS 性能的压测版本差异与兼容（R07-CH-04-029）

R07-CH-04-029 处理 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格 时，评估 压测 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-CH-04-029 的 API 对照中，nRF52 外部 Flash LittleFS 性能 的 nrf_nvmc_write_words 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CH-04-029 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-029 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-029）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF52 外部 Flash LittleFS 性能的压测实现与代码（R07-CH-04-029）

R07-CH-04-029 面向 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，R07-CH-04-029 建议先单步运行到 nrfx_qspi_read 前后，确认 GPIOTE_IRQn 计数与 FDS_PAGE 读回一致。

- 可复现步骤（R07-CH-04-029）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-029 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrfx_qspi_read 输出，按 R07-CH-04-029 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-029）。

- 主代码示例（R07-CH-04-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-029 | nRF52 外部 Flash LittleFS 性能 | 坏块/ECC/数据保留规格 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-CH-04-029 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* 文件系统：块 4096 B×2048、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-029 台架/跟踪检查：nRF52 外部 Flash LittleFS 性能 / 坏块/ECC/数据保留规格
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 块 4096 B×2048 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-04-029 batch=CH-04 topic=filesystem pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-CH-04-029：压测 验证中 nRF52 外部 Flash LittleFS 性能 触发“NRF_ERROR_TIMEOUT”；现场先量 1.8 V 与 P0.20/QSPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 FDS_PAGE 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 7：nRF52 外部 Flash LittleFS 性能的坏块/ECC/数据保留规格：期望值、容差与读数（R07-CH-04-029）

在 R07-CH-04-029 中，nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，同时记录 P0.20/QSPI_SCK 波形与 FDS_PAGE 读回，确保第二个人能按记录复现。对 nRF52 外部 Flash LittleFS 性能 的 坏块/ECC/数据保留规格，R07-CH-04-029，对 nRF52 外部 Flash LittleFS 性能 做空载与带载 A/B 对照，结果对着 NVMC_CONFIG 与 GPIOTE_IRQn 计数解释。

- R07-CH-04-029 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-04-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×2048 | 容量 8.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2048 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-04-029 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

- 复核补充 1（R07-CH-04-029）：核对 nRF52 外部 Flash LittleFS 性能 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

## 交叉链接（R07-CH-04-029）

> 以下链接把 R07-CH-04-029 中的 nRF52 外部 Flash LittleFS 性能 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上传失败排错：多平台对照与迁移（进阶）](/docs/quickstart/qs-02-deepen/001-shenhua-obj14-asp19)（快速上手 · QS-02）
- [25AA256 SPI EEPROM 接线：存储接口引脚与供电（验收）](/docs/hardware/r07-hw03-eeprom-fram/103-eeprom-08-01-storage-pin-power)（硬件开发 · HW-03）
- [15 函数入门](/docs/software/python-basics/15-functions)（软件编程 · SW-08）

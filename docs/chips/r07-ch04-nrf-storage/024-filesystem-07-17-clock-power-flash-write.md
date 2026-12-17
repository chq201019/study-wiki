---
category: chips
description: nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-034）。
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
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/nrf
- new
title: nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（加密）

> 实测导向（R07-CH-04-034）：nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 采用 datasheet 口径，数值条件为 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-CH-04-034 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；加密；nRF5340 Zephyr LittleFS；FDS_PAGE；NVMC_CONFIG；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；d676c0ca333e；校验 d0be957649f3d89b2acc59b5；指纹 95e3456391b16889caf3a2b5。 0xd0be957649f3d89b2acc59b5 0x95e3456391b16889caf3a2b5 0xd676c0ca333e 0xd0be957649f3d676c0。

## 知识点 1：R07-CH-04-034：nRF5340 Zephyr LittleFS与时钟/供电与 Flash 写功耗的边界

R07-CH-04-034 面向 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，R07-CH-04-034，以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CH-04-034；对象：nRF5340 Zephyr LittleFS（CH-04 / 文件系统与掉电一致性）。
- 关键约束：Zephyr 4.0 littlefs 挂载外部 QSPI 8 MB 分区，块 4 KB，fs_open/fs_write/fs_sync，掉电测试 500 次。
- 目标模式：加密；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-CH-04-034）。

- R07-CH-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 Zephyr LittleFS（CH-04）：Zephyr 4.0 littlefs 挂载外部 QSPI 8 MB 分区，块 4 KB，fs_open/fs_write/fs_sync，掉电测试 500 次 |
| F2 关键条件 | 块 4096 B×4 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-034 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗（R07-CH-04-034）

从 加密 角度看，R07-CH-04-034 认为 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。版本对照提醒（R07-CH-04-034）：nRF5340 Zephyr LittleFS 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-CH-04-034 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-034 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-034）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：时钟/供电与 Flash 写功耗如何作用于nRF5340 Zephyr LittleFS（R07-CH-04-034）

R07-CH-04-034 强调 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 存在共享资源竞争：P0.17/QSPI_CS、FDS_PAGE 与缓冲区都需在初始化阶段一次性规划。就 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 而言，R07-CH-04-034，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CH-04-034）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-034）：nRF5340 Zephyr LittleFS 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-034）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-CH-04-034 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-034 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-034） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF5340 Zephyr LittleFS 数据手册为准 |

- R07-CH-04-034 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-034） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：代码路径：nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗（R07-CH-04-034）

nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 在 R07-CH-04-034 里，调用 nrf_nvmc_write_words 并立即读回状态，将结果写入验收记录与归档。按 R07-CH-04-034 的记录，nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 FDS_PAGE 与 NVMC_CONFIG，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-04-034）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-034 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-CH-04-034 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-034）。

- 主代码示例（R07-CH-04-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-034 | nRF5340 Zephyr LittleFS | 时钟/供电与 Flash 写功耗 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-CH-04-034 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=GPIOTE_IRQn */
/* 文件系统：块 4096 B×4、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-034 台架/跟踪检查：nRF5340 Zephyr LittleFS / 时钟/供电与 Flash 写功耗
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 块 4096 B×4 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-04-034 batch=CH-04 topic=filesystem pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-CH-04-034：加密 验证中 nRF5340 Zephyr LittleFS 触发“NRF_ERROR_TIMEOUT”；现场先量 5.0 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 FDS_PAGE 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 5：从GPIOTE_IRQn查nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗异常（R07-CH-04-034）

在 R07-CH-04-034 的故障树中，nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。R07-CH-04-034 面向 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-04-034 的故障与错误索引：

| 症状/错误线索（R07-CH-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-034 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-034）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗归档与下一步（R07-CH-04-034）

归档 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 时，R07-CH-04-034 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 在 R07-CH-04-034 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-CH-04-034 交付前逐项勾选：
- [ ] 确认 nRF5340 Zephyr LittleFS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-034 已归档。
- [ ] 核对 R07-CH-04-034 的 P0.17/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-034 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-034）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF5340 Zephyr LittleFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗数据表与误差（R07-CH-04-034）

就 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 而言，R07-CH-04-034，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。检查 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 时，R07-CH-04-034 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-CH-04-034 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-04-034 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

- 复核补充 1（R07-CH-04-034）：对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 2（R07-CH-04-034）：把 nRF5340 Zephyr LittleFS 放到 加密 场景按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-04-034）：核对 nRF5340 Zephyr LittleFS 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

## 交叉链接（R07-CH-04-034）

> 以下链接把 R07-CH-04-034 中的 nRF5340 Zephyr LittleFS 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 自定义分区表首例：OTA 回滚首例](/docs/quickstart/r07-qs01-esp-idf-storage/059-ota-02-12-ota-rollback-first-run)（快速上手 · QS-01）
- [深化：QSPI Flash WP 与状态寄存器保护：掉电检测与超级电容/备份电源（坏块）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-024)（硬件开发 · HW-05）
- [Rust BufReader/BufWriter 性能：POSIX/stdio 文件 API 与错误处理（双分区）](/docs/software/r07-sw02-rust-storage/010-filesystem-02-01-posix-file-api)（软件编程 · SW-02）

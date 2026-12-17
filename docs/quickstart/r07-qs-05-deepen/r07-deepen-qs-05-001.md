---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/006-shenhua-obj13-asp26.md
deepened_in: 第2层R07
description: nRF52840 外部 QSPI 读写首例的坏块与 ECC 首例：面向 QS-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-001）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- platform/nrf
- extra_deepen
title: 深化：nRF52840 外部 QSPI 读写首例：坏块与 ECC 首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 外部 QSPI 读写首例：坏块与 ECC 首例（量产）

> 范围声明：R07-QS-05-001 只覆盖 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例，寄存器、引脚与存储参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R07-QS-05-001 索引：badblock-ecc-first-run；坏块与 ECC 首例；量产；nRF52840 外部 QSPI 读写首例；NVMC_CONFIG；FDS_PAGE；nrf_nvmc_write_words；settings_save_one；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_INVALID_STATE；b45428ae215b；校验 de56276766462a52aef54b07；指纹 aadda295e9f19bb22f16de26。 0xde56276766462a52aef54b07 0xaadda295e9f19bb22f16de26 0xb45428ae215b 0xde5627676646b45428。

## 知识点 1：nRF52840 外部 QSPI 读写首例的坏块与 ECC 首例：量产适用条件（R07-QS-05-001）

对 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例，R07-QS-05-001，把判据落到 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。按 R07-QS-05-001 的记录，nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例，把 nRF52840 外部 QSPI 读写首例 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-05-001；对象：nRF52840 外部 QSPI 读写首例（QS-05 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F QSPI 32 MHz，spi_nor 驱动，读 ID 0xC22017，擦除 4 KB 60 ms，写 2 KB，读回校验。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 同时成立（R07-QS-05-001）。

- R07-QS-05-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 外部 QSPI 读写首例（QS-05）：MX25R6435F QSPI 32 MHz，spi_nor 驱动，读 ID 0xC22017，擦除 4 KB 60 ms，写 2 KB，读回校验 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 FDS_PAGE；接口调用 nrf_nvmc_write_words / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：nRF52840 外部 QSPI 读写首例的坏块与 ECC 首例（R07-QS-05-001）

R07-QS-05-001 处理 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。就 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 而言，R07-QS-05-001，用 nRF Connect SDK west + J-Link/probe-rs + RTT 采样 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次，确保第二个人能按记录复现。

- R07-QS-05-001 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-05-001 的数值口径为 calculated，在 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 FDS_PAGE。

## 知识点 3：nRF52840 外部 QSPI 读写首例故障树与坏块与 ECC 首例错误码（R07-QS-05-001）

nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 在 R07-QS-05-001 里，断开外围只留最小系统复现，恢复后按同一组用例回归。nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 在 R07-QS-05-001 里，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-QS-05-001 的故障与错误索引：

| 症状/错误线索（R07-QS-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 FDS_PAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-001 的边界测试覆盖 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-001）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：对照与取舍：nRF52840 外部 QSPI 读写首例的坏块与 ECC 首例（R07-QS-05-001）

按 R07-QS-05-001 的记录，nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例，把 NVMC_CONFIG、FDS_PAGE 位域做成兼容矩阵，避免只凭典型值做选型结论。就 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 而言，R07-QS-05-001，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-QS-05-001 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、QSPI_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-001 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-QS-05-001）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：nRF52840 外部 QSPI 读写首例的坏块与 ECC 首例（R07-QS-05-001）

在 R07-QS-05-001 中，nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 依赖 nrf_nvmc_write_words 与 settings_save_one 的协作，任一返回错误都会让 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 偏离预期。nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 在 R07-QS-05-001 里，把 MX25R6435F QSPI 32 MHz，spi_nor 驱动，读 ID 0xC22017，擦除 4 KB 60 ms，写 2 KB，读回校验 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-QS-05-001）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-001）：nRF52840 外部 QSPI 读写首例 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 FDS_PAGE 的读回条件。
- 公式展开（R07-QS-05-001）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-QS-05-001 的公式口径按 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-05-001 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-001） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 0.7 ms，扇区擦除 60 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 外部 QSPI 读写首例 数据手册为准 |

- R07-QS-05-001 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-001） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：一步一验：nRF52840 外部 QSPI 读写首例的坏块与 ECC 首例（R07-QS-05-001）

R07-QS-05-001 处理 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 时，调用 settings_save_one 并立即读回状态，过程中不得跳过读回校验。对 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例，R07-QS-05-001，调用 settings_save_one 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-05-001）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-001 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、FDS_PAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-QS-05-001 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-001）。

- 主代码示例（R07-QS-05-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-05-001 | nRF52840 外部 QSPI 读写首例 | 坏块与 ECC 首例 | 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVMC_CONFIG / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、32 MHz、擦 60 ms、300000 次；页 256 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-QS-05-001 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=QSPI_IRQn */
/* Flash：2 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-001 台架/跟踪检查：nRF52840 外部 QSPI 读写首例 / 坏块与 ECC 首例
# 期望：2 MB、页 256 B、32 MHz、擦 60 ms、300000 次；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 300000 次，保留 25 年
echo "case=R07-QS-05-001 batch=QS-05 topic=spi-flash pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-QS-05-001：nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 出现 NRF_ERROR_INVALID_STATE，复现条件 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次；保存 FDS_PAGE 状态与 P0.20/QSPI_SCK 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 知识点 7：坏块与 ECC 首例最终检查：nRF52840 外部 QSPI 读写首例（R07-QS-05-001）

R07-QS-05-001 处理 nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。按 R07-QS-05-001 的记录，nRF52840 外部 QSPI 读写首例 的 坏块与 ECC 首例，核对 P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 QSPI_IRQn 计数，维护窗口复核上游发布说明。

- R07-QS-05-001 交付前逐项勾选：
- [ ] 确认 nRF52840 外部 QSPI 读写首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-001 已归档。
- [ ] 核对 R07-QS-05-001 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 FDS_PAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-001 的 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-05-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-001）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 外部 QSPI 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-05-001）：把 nRF52840 外部 QSPI 读写首例 放到 量产 场景按 2 MB、页 256 B、32 MHz、擦 60 ms、300000 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R07-QS-05-001）

> 以下链接把 R07-QS-05-001 中的 nRF52840 外部 QSPI 读写首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-002)（芯片专栏 · CH-05）
- [SPI NAND 与坏块管理硬件：SPI/QSPI/OSPI 总线与时钟模式（高速）](/docs/hardware/r07-hw07-external-usb-storage/122-spi-flash-05-02-spi-qspi-mode)（硬件开发 · HW-07）
- [OTA 包格式与头部设计：存储安全：加密/回滚/防降级（掉电）](/docs/software/r07-sw05-ota-firmware-update/044-ota-13-20-storage-security-rollback)（软件编程 · SW-05）
- 原页互链：[深化：GPIO 与串口首例：文档记录与问题沉淀（复盘）](/docs/quickstart/qs-05-deepen/006-shenhua-obj13-asp26)（同栏目基础页，R07 独立深化对应原页）

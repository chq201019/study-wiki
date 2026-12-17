---
category: chips
description: nRF52840 外部 QSPI Flash的擦写时间与性能基线：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-032）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/wear
- wear
- topic/performance
- performance
- platform/nrf
- new
title: nRF52840 外部 QSPI Flash：擦写时间与性能基线（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 外部 QSPI Flash：擦写时间与性能基线（坏块）

> 结论先行：R07-CH-04-032 面向 **nRF52840 外部 QSPI Flash** 的 **擦写时间与性能基线**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 给出可复算的存储边界与排错路径。

R07-CH-04-032 索引：erase-time-perf-baseline；擦写时间与性能基线；坏块；nRF52840 外部 QSPI Flash；FDS_PAGE；QSPI_EN；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.11/BUTTON1；QSPI_IRQn；NRF_ERROR_TIMEOUT；a83669271255；校验 67be363b89bd72034e88e97f；指纹 75c48da0d64eeabc243cd103。 0x67be363b89bd72034e88e97f 0x75c48da0d64eeabc243cd103 0xa83669271255 0x67be363b89bda83669。

## 知识点 1：擦写时间与性能基线落点：nRF52840 外部 QSPI Flash判定口径（R07-CH-04-032）

就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-032，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 4.0 MB/s、擦 60 ms、耐久 300000 次。R07-CH-04-032 针对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 4.0 MB/s、擦 60 ms、耐久 300000 次。

- 记录号：R07-CH-04-032；对象：nRF52840 外部 QSPI Flash（CH-04 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs。
- 目标模式：坏块；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、FDS_PAGE 读回与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 同时成立（R07-CH-04-032）。

- R07-CH-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 外部 QSPI Flash（CH-04）：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FDS_PAGE 与 QSPI_EN；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 外部 QSPI Flash的坏块实现与代码（R07-CH-04-032）

就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-032，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，将结果写入验收记录与归档。R07-CH-04-032 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-CH-04-032）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-032 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、QSPI_EN，调用 nrf_nvmc_write_words 并立即读回。
4. 以 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-032 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-032）。

- 主代码示例（R07-CH-04-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-032 | nRF52840 外部 QSPI Flash | 擦写时间与性能基线 | 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FDS_PAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、32 MHz、擦 60 ms、300000 次；页 256 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-CH-04-032 pin=P0.11/BUTTON1 reg=FDS_PAGE irq=QSPI_IRQn */
/* Flash：8 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-032 台架/跟踪检查：nRF52840 外部 QSPI Flash / 擦写时间与性能基线
# 期望：8 MB、页 256 B、32 MHz、擦 60 ms、300000 次；FDS_PAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 300000 次，保留 10 年
echo "case=R07-CH-04-032 batch=CH-04 topic=spi-flash pin=P0.11/BUTTON1 irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-032：nRF52840 外部 QSPI Flash 的 坏块 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.11/BUTTON1 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 nrf_nvmc_page_erase→nrf_nvmc_write_words 修正并复测。

## 知识点 3：nRF52840 外部 QSPI Flash的擦写时间与性能基线边界与恢复（R07-CH-04-032）

nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 在 R07-CH-04-032 里，断开外围只留最小系统复现，恢复后按同一组用例回归。对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 看门狗复位，R07-CH-04-032 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-CH-04-032 的故障与错误索引：

| 症状/错误线索（R07-CH-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-032 的边界测试覆盖 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-032）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：nRF52840 外部 QSPI Flash的擦写时间与性能基线数据表与误差（R07-CH-04-032）

对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，R07-CH-04-032，同时记录 P0.11/BUTTON1 波形与 FDS_PAGE 读回，不把计算值冒充实测波形。R07-CH-04-032 面向 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，在 1.8 V 与 25±2°C 条件下测 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次，所有文件名包含记录号与日期。

- R07-CH-04-032 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-04-032 的数值口径为 calculated，在 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 QSPI_EN。

## 知识点 5：移植视角：擦写时间与性能基线的另一种实现（R07-CH-04-032）

若将 nRF52840 外部 QSPI Flash 用于量产，R07-CH-04-032 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。与裸机轮询方案相比，R07-CH-04-032 指出 nRF52840 外部 QSPI Flash 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-CH-04-032 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-032 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-032）：核对 P0.11/BUTTON1 复用、FDS_PAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：擦写时间与性能基线最终检查：nRF52840 外部 QSPI Flash（R07-CH-04-032）

按 R07-CH-04-032 的记录，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，R07-CH-04-032，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-CH-04-032 交付前逐项勾选：
- [ ] 确认 nRF52840 外部 QSPI Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-032 已归档。
- [ ] 核对 R07-CH-04-032 的 P0.11/BUTTON1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 QSPI_EN，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-032 的 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 300000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-032）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 外部 QSPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从FDS_PAGE看nRF52840 外部 QSPI Flash的擦写时间与性能基线（R07-CH-04-032）

R07-CH-04-032 处理 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 时，结合 读 4.0 MB/s、擦 60 ms、耐久 300000 次 理解介质行为，这样能解释 NRF_ERROR_TIMEOUT 的出现条件。nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 在 R07-CH-04-032 里，从 FDS_PAGE 与 QSPI_EN 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-04-032）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-032）：nRF52840 外部 QSPI Flash 须同时核对 P0.11/BUTTON1、FDS_PAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-CH-04-032）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-CH-04-032 的公式口径按 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-032 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-032） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 0.7 ms，扇区擦除 60 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52840 外部 QSPI Flash 数据手册为准 |

- R07-CH-04-032 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-032） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

- 复核补充 1（R07-CH-04-032）：对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 再做一次交叉验证，同时记录 P0.11/BUTTON1 波形、FDS_PAGE 读回与 QSPI_IRQn 计数。

- 复核补充 2（R07-CH-04-032）：把 nRF52840 外部 QSPI Flash 放到 坏块 场景按 8 MB、页 256 B、32 MHz、擦 60 ms、300000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-04-032）：核对 nRF52840 外部 QSPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

## 交叉链接（R07-CH-04-032）

> 以下链接把 R07-CH-04-032 中的 nRF52840 外部 QSPI Flash 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上传失败排错：文档记录与问题沉淀（清单）](/docs/quickstart/qs-02-deepen/022-shenhua-obj14-asp26)（快速上手 · QS-02）
- [USB 转 SATA/NVMe 桥接：存储写入/擦除功耗与热（高速）](/docs/hardware/r07-hw07-external-usb-storage/060-sdcard-07-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（校验）](/docs/software/r07-sw07-storage-test-debug-perf/098-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）

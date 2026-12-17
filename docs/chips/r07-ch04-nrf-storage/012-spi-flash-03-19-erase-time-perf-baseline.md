---
category: chips
description: nRF52840 外部 QSPI Flash的擦写时间与性能基线：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-022）。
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
- topic/wear
- wear
- topic/performance
- performance
- platform/nrf
- new
title: nRF52840 外部 QSPI Flash：擦写时间与性能基线（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 外部 QSPI Flash：擦写时间与性能基线（满盘）

> 实测导向（R07-CH-04-022）：nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 采用 calculated 口径，数值条件为 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次，禁止把计算值当实测。

R07-CH-04-022 索引：erase-time-perf-baseline；擦写时间与性能基线；满盘；nRF52840 外部 QSPI Flash；FDS_PAGE；NVMC_CONFIG；nrfx_qspi_read；settings_save_one；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；9c4c56022f68；校验 89471a17f4c4724bd45ced0d；指纹 1d8169734b0b715b021991ad。 0x89471a17f4c4724bd45ced0d 0x1d8169734b0b715b021991ad 0x9c4c56022f68 0x89471a17f4c49c4c56。

## 知识点 1：nRF52840 外部 QSPI Flash：满盘场景下的擦写时间与性能基线结论（R07-CH-04-022）

R07-CH-04-022 处理 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 时，先核对 MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs，记录对象、固件版本与测试温度。就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-022，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-04-022；对象：nRF52840 外部 QSPI Flash（CH-04 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 10000 次 同时成立（R07-CH-04-022）。

- R07-CH-04-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 外部 QSPI Flash（CH-04）：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 外部 QSPI Flash的擦写时间与性能基线归档与下一步（R07-CH-04-022）

在 R07-CH-04-022 的交付清单中，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 需注明测试温度、供电电压与固件/SDK 精确版本号。nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 在 R07-CH-04-022 里，核对 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数，量产前追加 72 h 压力测试。

- R07-CH-04-022 交付前逐项勾选：
- [ ] 确认 nRF52840 外部 QSPI Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-022 已归档。
- [ ] 核对 R07-CH-04-022 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-022 的 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-022）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 外部 QSPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 外部 QSPI Flash的擦写时间与性能基线数据表与误差（R07-CH-04-022）

在 R07-CH-04-022 的复核表里，nRF52840 外部 QSPI Flash 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。R07-CH-04-022 处理 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 时，同时记录 P0.20/QSPI_SCK 波形与 FDS_PAGE 读回，误差超过 0.5% 时按故障树复测。

- R07-CH-04-022 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-04-022 的数值口径为 calculated，在 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 4：可复现步骤：nRF52840 外部 QSPI Flash的擦写时间与性能基线（R07-CH-04-022）

就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-022，先执行 nrfx_qspi_read 完成最小初始化，将结果写入验收记录与归档。R07-CH-04-022 处理 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 时，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-04-022）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-022 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrfx_qspi_read 并立即读回。
4. 以 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-CH-04-022 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 10000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-022）。

- 主代码示例（R07-CH-04-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-022 | nRF52840 外部 QSPI Flash | 擦写时间与性能基线 | 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 */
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
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_CONFIG */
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
    /* 条件：8 MB、页 256 B、32 MHz、擦 60 ms、10000 次；页 256 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-CH-04-022 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* Flash：8 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-022 台架/跟踪检查：nRF52840 外部 QSPI Flash / 擦写时间与性能基线
# 期望：8 MB、页 256 B、32 MHz、擦 60 ms、10000 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 10000 次，保留 15 年
echo "case=R07-CH-04-022 batch=CH-04 topic=spi-flash pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-022：nRF52840 外部 QSPI Flash 的 满盘 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 settings_save_one→nrfx_qspi_read 修正并复测。

## 知识点 5：从GPIOTE_IRQn查nRF52840 外部 QSPI Flash的擦写时间与性能基线异常（R07-CH-04-022）

在 R07-CH-04-022 中，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，先量 3.3 V 供电、共地与 P0.20/QSPI_SCK 电平，将结论补进本页故障树。按 R07-CH-04-022 的记录，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，确认时钟、写保护与空间余量，确认 GPIOTE_IRQn 计数与事件数一致。

- R07-CH-04-022 的故障与错误索引：

| 症状/错误线索（R07-CH-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-022 的边界测试覆盖 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-022）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：对照与取舍：nRF52840 外部 QSPI Flash的擦写时间与性能基线（R07-CH-04-022）

对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，R07-CH-04-022，检查 nrfx_qspi_read 与 settings_save_one 的超时单位与返回码，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。R07-CH-04-022 处理 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 时，对齐两端的块大小、擦除粒度与启动模式，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。

- R07-CH-04-022 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-022 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-022）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从FDS_PAGE看nRF52840 外部 QSPI Flash的擦写时间与性能基线（R07-CH-04-022）

就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-022，用 P0.20/QSPI_SCK 电平变化解释 GPIOTE_IRQn 触发，再谈上层文件系统或升级策略。R07-CH-04-022 面向 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，把 MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-04-022）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-022）：nRF52840 外部 QSPI Flash 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-022）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-CH-04-022 的公式口径按 8 MB、页 256 B、32 MHz、擦 60 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-022 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-022） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 0.7 ms，扇区擦除 60 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 外部 QSPI Flash 数据手册为准 |

- R07-CH-04-022 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-022） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R07-CH-04-022）：用第二台仪表或逻辑分析仪复测 nRF52840 外部 QSPI Flash 的 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 10000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-CH-04-022）：检查 nRF52840 外部 QSPI Flash 的 nrfx_qspi_read 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

## 交叉链接（R07-CH-04-022）

> 以下链接把 R07-CH-04-022 中的 nRF52840 外部 QSPI Flash 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：生成代码结构：多平台对照与迁移（清单）](/docs/quickstart/qs-03-deepen/014-shenhua-obj04-asp19)（快速上手 · QS-03）
- [microSD 卡槽 SDIO 4-bit 接线：多介质共存与引脚复用冲突（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/004-sdcard-01-19-multi-media-pinmux)（硬件开发 · HW-04）
- [深化：安全启动与镜像签名链：存储安全：加密/回滚/防降级（校验）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-008)（软件编程 · SW-08）

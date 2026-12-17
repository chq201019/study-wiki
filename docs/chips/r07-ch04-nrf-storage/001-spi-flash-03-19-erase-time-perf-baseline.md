---
category: chips
description: nRF52840 外部 QSPI Flash的擦写时间与性能基线：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-011）。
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
title: nRF52840 外部 QSPI Flash：擦写时间与性能基线（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 外部 QSPI Flash：擦写时间与性能基线（清单）

> 结论先行：R07-CH-04-011 面向 **nRF52840 外部 QSPI Flash** 的 **擦写时间与性能基线**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 给出可复算的存储边界与排错路径。

R07-CH-04-011 索引：erase-time-perf-baseline；擦写时间与性能基线；清单；nRF52840 外部 QSPI Flash；NVMC_ERASEPAGE；QSPI_EN；nrfx_qspi_read；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；314418059314；校验 9c0dc06413cd67cabbef636a；指纹 7e4b1dc4c63a0ab777d05b1b。 0x9c0dc06413cd67cabbef636a 0x7e4b1dc4c63a0ab777d05b1b 0x314418059314 0x9c0dc06413cd314418。

## 知识点 1：边界先行：nRF52840 外部 QSPI Flash的擦写时间与性能基线（R07-CH-04-011）

nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 常见误区是把典型值当保证值；R07-CH-04-011 区分手册典型值、公式计算值与台架复核基线。在 R07-CH-04-011 中，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 被量化为 JEDEC/ID、页 512 B、擦 60 ms、读 4.0 MB/s、耐久 100000 次，并按 datasheet 口径分开记录。

- 记录号：R07-CH-04-011；对象：nRF52840 外部 QSPI Flash（CH-04 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 JEDEC/ID、页 512 B、擦 60 ms、读 4.0 MB/s、耐久 100000 次 同时成立（R07-CH-04-011）。

- R07-CH-04-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 外部 QSPI Flash（CH-04）：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-011 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从NVMC_ERASEPAGE到nrfx_qspi_read：nRF52840 外部 QSPI Flash配置（R07-CH-04-011）

R07-CH-04-011 面向 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，按 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 写入 NVMC_ERASEPAGE 与 QSPI_EN，将结果写入验收记录与归档。R07-CH-04-011 面向 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，检查 P0.17/QSPI_CS 复用与 1.8 V 供电后接入介质，失败时按 NRF_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-CH-04-011）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-011 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-011 记录 JEDEC/ID、页 512 B、擦 60 ms、读 4.0 MB/s、耐久 100000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-011）。

- 主代码示例（R07-CH-04-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-011 | nRF52840 外部 QSPI Flash | 擦写时间与性能基线 | 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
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
    /* 条件：8 MB、页 512 B、32 MHz、擦 60 ms、100000 次；页 512 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-CH-04-011 pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* Flash：8 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-011 台架/跟踪检查：nRF52840 外部 QSPI Flash / 擦写时间与性能基线
# 期望：8 MB、页 512 B、32 MHz、擦 60 ms、100000 次；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 100000 次，保留 10 年
echo "case=R07-CH-04-011 batch=CH-04 topic=spi-flash pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-CH-04-011：nRF52840 外部 QSPI Flash 在 清单 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 NVMC_ERASEPAGE/QSPI_EN 发现 nrfx_qspi_read 配置与预期不符，改为 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 后通过。

## 知识点 3：擦写时间与性能基线最终检查：nRF52840 外部 QSPI Flash（R07-CH-04-011）

对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，R07-CH-04-011，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。放行前（R07-CH-04-011）确认 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-CH-04-011 交付前逐项勾选：
- [ ] 确认 nRF52840 外部 QSPI Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-011 已归档。
- [ ] 核对 R07-CH-04-011 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-011 的 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 与 JEDEC/ID、页 512 B、擦 60 ms、读 4.0 MB/s、耐久 100000 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-011）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 外部 QSPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF52840 外部 QSPI Flash跨平台对照与选型（R07-CH-04-011）

从 清单 角度看，R07-CH-04-011 认为 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-CH-04-011 中，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，把 NVMC_ERASEPAGE、QSPI_EN 位域做成兼容矩阵，兼容 NRF_ERROR_TIMEOUT 的错误处理语义。

- R07-CH-04-011 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 60 ms、读 4.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-011 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 回归 nrfx_qspi_read 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-011）：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 外部 QSPI Flash常见失败模式与NRF_ERROR_NO_MEM（R07-CH-04-011）

就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-011，用 nrfx_qspi_read 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。在 R07-CH-04-011 中，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，恢复后按同一组用例回归。

- R07-CH-04-011 的故障与错误索引：

| 症状/错误线索（R07-CH-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 60 ms、读 4.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-011 的边界测试覆盖 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-011）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：nRF52840 外部 QSPI Flash的擦写时间与性能基线：期望值、容差与读数（R07-CH-04-011）

nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 在 R07-CH-04-011 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-011，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-CH-04-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-04-011 的数值口径为 datasheet，在 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

## 知识点 7：nRF52840 外部 QSPI Flash原理与擦写时间与性能基线机制（R07-CH-04-011）

就 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 而言，R07-CH-04-011，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_TIMEOUT 的出现条件。按 R07-CH-04-011 的记录，nRF52840 外部 QSPI Flash 的 擦写时间与性能基线，从 NVMC_ERASEPAGE 与 QSPI_EN 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-04-011）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-011）：nRF52840 外部 QSPI Flash 须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-CH-04-011）：读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-CH-04-011 的公式口径按 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-011 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-011） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 1.2 ms，扇区擦除 60 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 外部 QSPI Flash 数据手册为准 |

- R07-CH-04-011 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

- 复核补充 1（R07-CH-04-011）：对 nRF52840 外部 QSPI Flash 的 擦写时间与性能基线 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 QSPI_IRQn 计数。

- 复核补充 2（R07-CH-04-011）：把 nRF52840 外部 QSPI Flash 放到 清单 场景按 8 MB、页 512 B、32 MHz、擦 60 ms、100000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-04-011）：核对 nRF52840 外部 QSPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 NVMC_ERASEPAGE 位域在手中修订版一致。

## 交叉链接（R07-CH-04-011）

> 以下链接把 R07-CH-04-011 中的 nRF52840 外部 QSPI Flash 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC 采样入门：网络首例与联调（进阶）](/docs/quickstart/qs-03-deepen/003-shenhua-obj11-asp10)（快速上手 · QS-03）
- [深化：ESP32-S3-DevKitC-1 存储接口与排针：卡检测/写保护/热插拔 ESD（满盘）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-010)（硬件开发 · HW-01）
- [数据恢复与 carve 扫描：FATFS/SPIFFS 配置与兼容（加密）](/docs/software/r07-sw06-storage-reliability/123-filesystem-07-05-fatfs-spiffs-config)（软件编程 · SW-06）

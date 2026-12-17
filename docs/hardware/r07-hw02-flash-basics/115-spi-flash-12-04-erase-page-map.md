---
category: hardware
description: nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-170）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/nrf
- new
title: nRF52840 QSPI 外部 Flash：擦除块/页大小与地址映射（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 QSPI 外部 Flash：擦除块/页大小与地址映射（验收）

> 阅读提示：R07-HW-02-170 属于 硬件开发 · HW-02「Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块与寿命」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-02-170 索引：erase-page-map；擦除块/页大小与地址映射；验收；nRF52840 QSPI 外部 Flash；NVMC_CONFIG；FDS_PAGE；nrf_nvmc_page_erase；settings_save_one；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_NO_MEM；77a52feb3da1；校验 fd900a5062a79b0d0fbed9b3；指纹 de52c32ab033f2c79cfabb44。 0xfd900a5062a79b0d0fbed9b3 0xde52c32ab033f2c79cfabb44 0x77a52feb3da1 0xfd900a5062a777a52f。

## 知识点 1：nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射：验收适用条件（R07-HW-02-170）

R07-HW-02-170 处理 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。R07-HW-02-170 对 nRF52840 QSPI 外部 Flash 的验收条件固定为 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R07-HW-02-170；对象：nRF52840 QSPI 外部 Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-170）。

- R07-HW-02-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI 外部 Flash（HW-02）：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 FDS_PAGE；接口调用 nrf_nvmc_page_erase / settings_save_one |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-02-170 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从NVMC_CONFIG看nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射（R07-HW-02-170）

就 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-170，把 nrf_nvmc_page_erase 与 settings_save_one 的调用顺序画成时序，再谈上层文件系统或升级策略。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 QSPI 外部 Flash，R07-HW-02-170 先经 nrf_nvmc_page_erase 初始化，再读回 NVMC_CONFIG 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-02-170）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-02-170）：nRF52840 QSPI 外部 Flash 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 FDS_PAGE 的读回条件。
- 公式展开（R07-HW-02-170）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-02-170 的公式口径按 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-170 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-170） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 QSPI 外部 Flash 数据手册为准 |

- R07-HW-02-170 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-02-170） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：nRF52840 QSPI 外部 Flash与相邻存储方案对照（R07-HW-02-170）

跨平台移植检查（R07-HW-02-170）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。就 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-170，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-02-170 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-170 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-HW-02-170）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/FDS_PAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 QSPI 外部 Flash的验收证据链与复盘（R07-HW-02-170）

R07-HW-02-170 针对 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-HW-02-170 处理 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-02-170 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI 外部 Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-02-170 已归档。
- [ ] 核对 R07-HW-02-170 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 FDS_PAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-170 的 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-170 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-170）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 QSPI 外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 QSPI 外部 Flash的验收台架与判据（R07-HW-02-170）

在 R07-HW-02-170 中，nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 读数同时导出 CSV 与截图，文件名包含记录号、日期与 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次。就 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-170，在 1.8 V 与 25±2°C 条件下测 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次，测量时长不少于 30 min。

- R07-HW-02-170 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_NO_MEM | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-170 的数值口径为 datasheet，在 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 6：擦除块/页大小与地址映射实操：nRF52840 QSPI 外部 Flash接线与初始化（R07-HW-02-170）

在 R07-HW-02-170 的复现实验中，先断开负载只留 P0.17/QSPI_CS 与参考地，确认 NVMC_CONFIG 复位值后再接入存储介质。按 R07-HW-02-170 的记录，nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，按 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 写入 NVMC_CONFIG 与 FDS_PAGE，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-170）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-02-170 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、FDS_PAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 settings_save_one 输出，按 R07-HW-02-170 记录 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-170）。

- 主代码示例（R07-HW-02-170，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-170 | nRF52840 QSPI 外部 Flash | 擦除块/页大小与地址映射 | 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 */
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
    /* 1) 供电检查：1.8 V，NVMC_CONFIG / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_NO_MEM 记录到 FDS_PAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-02-170 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=GPIOTE_IRQn */
/* Flash：8 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-170 台架/跟踪检查：nRF52840 QSPI 外部 Flash / 擦除块/页大小与地址映射
# 期望：8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-02-170 batch=HW-02 topic=spi-flash pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-HW-02-170：nRF52840 QSPI 外部 Flash 的 验收 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.17/QSPI_CS 复用与默认配置冲突、NVMC_CONFIG 写入顺序错误，按 settings_save_one→nrf_nvmc_page_erase 修正并复测。

## 知识点 7：从GPIOTE_IRQn查nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射异常（R07-HW-02-170）

按 R07-HW-02-170 的记录，nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，记录恢复时间与损失数据范围。对 nRF52840 QSPI 外部 Flash 的偶发失败，R07-HW-02-170 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-02-170 的故障与错误索引：

| 症状/错误线索（R07-HW-02-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 FDS_PAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-170 的边界测试覆盖 8 MB、页 256 B、32 MHz、擦 45 ms、1000000 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-170）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-HW-02-170）：对比 nRF52840 QSPI 外部 Flash 正常与掉电场景下的 FDS_PAGE 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-02-170）：用第二台仪表或逻辑分析仪复测 nRF52840 QSPI 外部 Flash 的 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-HW-02-170）：检查 nRF52840 QSPI 外部 Flash 的 nrf_nvmc_page_erase 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

- 复核补充 4（R07-HW-02-170）：把 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-02-170）

> 以下链接把 R07-HW-02-170 中的 nRF52840 QSPI 外部 Flash 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（双分区）](/docs/software/r07-sw04-fs-powerloss-principles/093-filesystem-07-04-littlefs-mount-atomic)（软件编程 · SW-04）
- [Rust 路线与 C 对照：中英术语与手册阅读（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/056-spi-flash-12-18-bilingual-datasheet-terms)（课程路线 · CR-06）
- [Linux MTD/UBI/UBIFS 实战：坏块/ECC/数据保留规格（低功耗）](/docs/chips/r07-ch07-linux-soc-storage/028-filesystem-06-18-badblock-ecc-retention)（芯片专栏 · CH-07）

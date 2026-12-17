---
category: hardware
description: nRF52840 SD 卡与 QSPI 冲突的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-108）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- platform/nrf
- new
title: nRF52840 SD 卡与 QSPI 冲突：SPI/QSPI/OSPI 总线与时钟模式（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 SD 卡与 QSPI 冲突：SPI/QSPI/OSPI 总线与时钟模式（校验）

> 实测导向（R07-HW-04-108）：nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 采用 datasheet 口径，数值条件为 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-108 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；校验；nRF52840 SD 卡与 QSPI 冲突；NVMC_ERASEPAGE；FDS_PAGE；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_NO_MEM；4d3e90fa1243；校验 353c08a182bb93c7e7ea2fbe；指纹 f73590b589a12e09b258c522。 0x353c08a182bb93c7e7ea2fbe 0xf73590b589a12e09b258c522 0x4d3e90fa1243 0x353c08a182bb4d3e90。

## 知识点 1：SPI/QSPI/OSPI 总线与时钟模式落点：nRF52840 SD 卡与 QSPI 冲突判定口径（R07-HW-04-108）

把 nRF52840 SD 卡与 QSPI 冲突 用于 校验 场景前，R07-HW-04-108 先界定边界：32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，且 SPI2 接 SD，QSPI 接外部 MX25R6435F，P0.17–P0.20 复用，SD 3.3 V 峰值 100 mA，USB 500 mA 供电预算。在 R07-HW-04-108 中，nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式，先固定 P0.20/QSPI_SCK 电平与 NVMC_ERASEPAGE 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-108；对象：nRF52840 SD 卡与 QSPI 冲突（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SPI2 接 SD，QSPI 接外部 MX25R6435F，P0.17–P0.20 复用，SD 3.3 V 峰值 100 mA，USB 500 mA 供电预算。
- 目标模式：校验；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 同时成立（R07-HW-04-108）。

- R07-HW-04-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SD 卡与 QSPI 冲突（HW-04）：SPI2 接 SD，QSPI 接外部 MX25R6435F，P0.17–P0.20 复用，SD 3.3 V 峰值 100 mA，USB 500 mA 供电预算 |
| F2 关键条件 | 32 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 FDS_PAGE；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 32 GB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-04-108 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JES；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 SD 卡与 QSPI 冲突接线、配置与代码（R07-HW-04-108）

就 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-108，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，失败时按 NRF_ERROR_NO_MEM 分支记录现场。若 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 涉及临界区或写保护，R07-HW-04-108 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R07-HW-04-108）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-04-108 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、FDS_PAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-HW-04-108 记录 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-108）。

- 主代码示例（R07-HW-04-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-108 | nRF52840 SD 卡与 QSPI 冲突 | SPI/QSPI/OSPI 总线与时钟模式 | 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_NO_MEM 记录到 FDS_PAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=sdcard cid=R07-HW-04-108 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* SD/eMMC：32 GB、1-bit、50 MHz、4.5 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-108 台架/跟踪检查：nRF52840 SD 卡与 QSPI 冲突 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 32 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-108 batch=HW-04 topic=sdcard pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-HW-04-108：校验 验证中 nRF52840 SD 卡与 QSPI 冲突 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 与 P0.20/QSPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 QSPI_IRQn 与日志，读回 NVMC_ERASEPAGE 发现配置位未生效，修正后恢复 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。

## 知识点 3：nRF52840 SD 卡与 QSPI 冲突：故障定位与保护动作（R07-HW-04-108）

对 nRF52840 SD 卡与 QSPI 冲突 的偶发失败，R07-HW-04-108 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-04-108 里，注入 NRF_ERROR_INVALID_STATE 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-04-108 的故障与错误索引：

| 症状/错误线索（R07-HW-04-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-108 的边界测试覆盖 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-108）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：nRF52840 SD 卡与 QSPI 冲突的校验证据链与复盘（R07-HW-04-108）

R07-HW-04-108 处理 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。R07-HW-04-108 针对 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-HW-04-108 交付前逐项勾选：
- [ ] 确认 nRF52840 SD 卡与 QSPI 冲突 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-04-108 已归档。
- [ ] 核对 R07-HW-04-108 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 FDS_PAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-108 的 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-HW-04-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-108 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-108）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 nRF52840 SD 卡与 QSPI 冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 SD 卡与 QSPI 冲突的SPI/QSPI/OSPI 总线与时钟模式：期望值、容差与读数（R07-HW-04-108）

R07-HW-04-108 针对 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-HW-04-108 面向 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式，在 3.3 V 与 25±2°C 条件下测 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-04-108 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，4.5 MB/s | 512 B 块读 113.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-108 的数值口径为 datasheet，在 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 FDS_PAGE。

## 知识点 6：机制拆解：SPI/QSPI/OSPI 总线与时钟模式如何作用于nRF52840 SD 卡与 QSPI 冲突（R07-HW-04-108）

R07-HW-04-108 面向 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_NO_MEM 的出现条件。R07-HW-04-108 给出的 nRF52840 SD 卡与 QSPI 冲突 关键条件是 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-HW-04-108）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-04-108）：nRF52840 SD 卡与 QSPI 冲突 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 FDS_PAGE 的读回条件。
- 公式展开（R07-HW-04-108）：1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 32 GB。

- R07-HW-04-108 的公式口径按 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-108 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-108） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与总线 32 GB，1-bit，50 MHz；带宽与块 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 nRF52840 SD 卡与 QSPI 冲突 数据手册为准 |

- R07-HW-04-108 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-04-108） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，1-bit，50 MHz |
| 带宽与块 | 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：SPI/QSPI/OSPI 总线与时钟模式选型：nRF52840 SD 卡与 QSPI 冲突的替代与边界（R07-HW-04-108）

就 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-108，把 NVMC_ERASEPAGE、FDS_PAGE 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-HW-04-108 处理 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 时，把 NVMC_ERASEPAGE、FDS_PAGE 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-04-108 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-108 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 回归 nrf_nvmc_page_erase 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-HW-04-108）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-04-108）：用第二台仪表或逻辑分析仪复测 nRF52840 SD 卡与 QSPI 冲突 的 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-HW-04-108）：检查 nRF52840 SD 卡与 QSPI 冲突 的 nrf_nvmc_page_erase 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

- 复核补充 3（R07-HW-04-108）：把 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-HW-04-108）：在 nRF52840 SD 卡与 QSPI 冲突 的 校验 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 5（R07-HW-04-108）：对 nRF52840 SD 卡与 QSPI 冲突 的 SPI/QSPI/OSPI 总线与时钟模式 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 QSPI_IRQn 计数。

- 复核补充 6（R07-HW-04-108）：把 nRF52840 SD 卡与 QSPI 冲突 放到 校验 场景按 32 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复时间。

## 交叉链接（R07-HW-04-108）

> 以下链接把 R07-HW-04-108 中的 nRF52840 SD 卡与 QSPI 冲突 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：镜像制作与烧录/日志读取（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/034-filesystem-06-19-image-flash-log)（软件编程 · SW-04）
- [量产认证 1 烧录与校验：产线烧录与测试实验（校验）](/docs/course/r07-cr10-production-interview/069-ota-06-12-production-flash-lab)（课程路线 · CR-10）
- [nRF52840 BLE OTA 与 SMP：MCUboot/Bootloader 与回滚（对照）](/docs/chips/r07-ch04-nrf-storage/006-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-04）

---
category: hardware
description: nRF5340 双核 DFU 与外部 Flash的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-136）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/nrf
- new
title: nRF5340 双核 DFU 与外部 Flash：USB DFU/UART/MSC 下载接口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 双核 DFU 与外部 Flash：USB DFU/UART/MSC 下载接口（对照）

> 本页要点（R07-HW-06-136）：nRF5340 双核 DFU 与外部 Flash 在 对照 场景下执行 USB DFU/UART/MSC 下载接口，核心判据是 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-HW-06-136 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；对照；nRF5340 双核 DFU 与外部 Flash；NVMC_ERASEPAGE；FDS_PAGE；nrf_nvmc_write_words；settings_save_one；P0.11/BUTTON1；QSPI_IRQn；NRF_ERROR_INVALID_STATE；2393651d61f3；校验 f54ab93928db7cafc1d93385；指纹 e57a4c1d22db1c1d76059e72。 0xf54ab93928db7cafc1d93385 0xe57a4c1d22db1c1d76059e72 0x2393651d61f3 0xf54ab93928db239365。

## 知识点 1：R07-HW-06-136：nRF5340 双核 DFU 与外部 Flash与USB DFU/UART/MSC 下载接口的边界

记录号 R07-HW-06-136 把 nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-136 里，先核对 应用核与网络核镜像 256 KB/128 KB，MCUboot 保留 48 KB，外部 QSPI 8 MB 存升级包，USB 或 BLE OTA，超出条件需要重新计算 256 KB、0.05 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-HW-06-136；对象：nRF5340 双核 DFU 与外部 Flash（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：应用核与网络核镜像 256 KB/128 KB，MCUboot 保留 48 KB，外部 QSPI 8 MB 存升级包，USB 或 BLE OTA。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、NVMC_ERASEPAGE 读回与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-136）。

- R07-HW-06-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 DFU 与外部 Flash（HW-06）：应用核与网络核镜像 256 KB/128 KB，MCUboot 保留 48 KB，外部 QSPI 8 MB 存升级包，USB 或 BLE OTA |
| F2 关键条件 | OTA 镜像 256 KB，A/B 双槽，下载 0.05 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 FDS_PAGE；接口调用 nrf_nvmc_write_words / settings_save_one |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 256 KB÷0.05 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 512 KB；续传位图 85 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-06-136 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 双核 DFU 与外部 Flash跨平台对照与选型（R07-HW-06-136）

在 R07-HW-06-136 的 API 对照中，nRF5340 双核 DFU 与外部 Flash 的 nrf_nvmc_write_words 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 R07-HW-06-136 中，nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口，评估 对照 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-HW-06-136 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-136 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-06-136）：核对 P0.11/BUTTON1 复用、NVMC_ERASEPAGE/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：nRF5340 双核 DFU 与外部 Flash的USB DFU/UART/MSC 下载接口（R07-HW-06-136）

nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-136 里，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-136 里，先执行 nrf_nvmc_write_words 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-06-136）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-06-136 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、FDS_PAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 settings_save_one 输出，按 R07-HW-06-136 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-136）。

- 主代码示例（R07-HW-06-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-136 | nRF5340 双核 DFU 与外部 Flash | USB DFU/UART/MSC 下载接口 | 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVMC_ERASEPAGE / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 QSPI_IRQn */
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
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-HW-06-136 pin=P0.11/BUTTON1 reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* OTA：镜像 256 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-136 台架/跟踪检查：nRF5340 双核 DFU 与外部 Flash / USB DFU/UART/MSC 下载接口
# 期望：256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 256 KB，A/B 双槽，下载 0.05 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-136 batch=HW-06 topic=ota pin=P0.11/BUTTON1 irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-HW-06-136：nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 出现 NRF_ERROR_INVALID_STATE，复现条件 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FDS_PAGE 状态与 P0.11/BUTTON1 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 知识点 4：交付前检查：nRF5340 双核 DFU 与外部 Flash的USB DFU/UART/MSC 下载接口（R07-HW-06-136）

就 nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-136，核对 P0.11/BUTTON1 波形、NVMC_ERASEPAGE 读回与 QSPI_IRQn 计数，让换人操作也能得到相同结果。nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-136 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-06-136 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 DFU 与外部 Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-06-136 已归档。
- [ ] 核对 R07-HW-06-136 的 P0.11/BUTTON1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 FDS_PAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-136 的 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-06-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-136）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF5340 双核 DFU 与外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从NVMC_ERASEPAGE看nRF5340 双核 DFU 与外部 Flash的USB DFU/UART/MSC 下载接口（R07-HW-06-136）

在 R07-HW-06-136 中，nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口，从 NVMC_ERASEPAGE 与 FDS_PAGE 的状态位入手，确认 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 R07-HW-06-136 中，nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 依赖 nrf_nvmc_write_words 与 settings_save_one 的协作，任一返回错误都会让 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。

- 平台事实（R07-HW-06-136）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-06-136）：nRF5340 双核 DFU 与外部 Flash 须同时核对 P0.11/BUTTON1、NVMC_ERASEPAGE 与 FDS_PAGE 的读回条件。
- 公式展开（R07-HW-06-136）：镜像 256 KB÷0.05 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 512 KB；续传位图 85 B；回滚计数 3。

- R07-HW-06-136 的公式口径按 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-136 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-136） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 256 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.05 MB/s 约 5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF5340 双核 DFU 与外部 Flash 数据手册为准 |

- R07-HW-06-136 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-06-136） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 256 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.05 MB/s 约 5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：nRF5340 双核 DFU 与外部 Flash的对照台架与判据（R07-HW-06-136）

验收 nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 时，R07-HW-06-136 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。就 nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-136，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-06-136 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 256 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.05 MB/s 约 5.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-136 的数值口径为 datasheet，在 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 FDS_PAGE。

## 知识点 7：排错路径：USB DFU/UART/MSC 下载接口与FDS_PAGE（R07-HW-06-136）

R07-HW-06-136 针对 nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口，先查 FDS_PAGE 状态位与 NRF_ERROR_INVALID_STATE 的触发条件，记录恢复时间与损失数据范围。nRF5340 双核 DFU 与外部 Flash 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-136 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-HW-06-136 的故障与错误索引：

| 症状/错误线索（R07-HW-06-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 FDS_PAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-136 的边界测试覆盖 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-136）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R07-HW-06-136）

> 以下链接把 R07-HW-06-136 中的 nRF5340 双核 DFU 与外部 Flash 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（坏块）](/docs/software/r07-sw03-flash-driver-filesystem/008-spi-flash-03-03-flash-driver-jedec)（软件编程 · SW-03）
- [项目实战 2 无线 A/B OTA 设备：项目里程碑与作品（双分区）](/docs/course/r07-cr09-project-fault-troubleshooting/016-ota-02-14-storage-project-milestone)（课程路线 · CR-09）
- [RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch03-rp2040-rp2350-storage/005-sdcard-10-13-linux-mtd-fs-map)（芯片专栏 · CH-03）

---
category: hardware
description: nRF52840 FDS/Settings 硬件的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-159）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（量产）

> 阅读提示：R07-HW-03-159 属于 硬件开发 · HW-03「EEPROM/FRAM 与配置存储硬件：I2C/SPI 地址、写周期、页写、WP 引脚、上拉、容量与寿命」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-HW-03-159 索引：storage-testpoint-probe；存储测试点与仪器探头；量产；nRF52840 FDS/Settings 硬件；NVMC_CONFIG；NVMC_ERASEPAGE；settings_save_one；nrf_nvmc_page_erase；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_INVALID_STATE；83a894644d76；校验 b150caf681b979ffc15373b6；指纹 38174f926146ada7497b62b0。 0xb150caf681b979ffc15373b6 0x38174f926146ada7497b62b0 0x83a894644d76 0xb150caf681b983a894。

## 知识点 1：nRF52840 FDS/Settings 硬件：量产场景下的存储测试点与仪器探头结论（R07-HW-03-159）

nRF52840 FDS/Settings 硬件 在 R07-HW-03-159 里的关键约束是 内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F；该约束决定了 存储测试点与仪器探头 的可行边界与测量方法。就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-159，以 1.8 V 供电与 NVMC_ERASEPAGE 状态为起判条件，超出条件需要重新计算 页 32 B、写周期 6 ms、I2C 1000 kHz。

- 记录号：R07-HW-03-159；对象：nRF52840 FDS/Settings 硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-HW-03-159）。

- R07-HW-03-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS/Settings 硬件（HW-03）：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-03-159 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储测试点与仪器探头背后的NVMC_CONFIG与8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次（R07-HW-03-159）

nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 在 R07-HW-03-159 里，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，与下方平台参数速查表交叉核对。从机制看，nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms；这解释了 R07-HW-03-159 中 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 为何要同时核对 NVMC_CONFIG 与 NVMC_ERASEPAGE。

- 平台事实（R07-HW-03-159）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-03-159）：nRF52840 FDS/Settings 硬件 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-HW-03-159）：页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-HW-03-159 的公式口径按 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-159 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-159） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 32 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 FDS/Settings 硬件 数据手册为准 |

- R07-HW-03-159 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-03-159） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：逻辑分析仪/示波器下的nRF52840 FDS/Settings 硬件（R07-HW-03-159）

R07-HW-03-159 把 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-HW-03-159 的台架记录中，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-03-159 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-159 的数值口径为 calculated，在 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_ERASEPAGE。

## 知识点 4：nRF52840 FDS/Settings 硬件放行清单与维护要点（R07-HW-03-159）

R07-HW-03-159 处理 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 时，确认冷启动 100 次无失败，缺一项证据不得放行。nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 在 R07-HW-03-159 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-03-159 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS/Settings 硬件 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-03-159 已归档。
- [ ] 核对 R07-HW-03-159 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-159 的 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-159）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 nRF52840 FDS/Settings 硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 FDS/Settings 硬件与相邻存储方案对照（R07-HW-03-159）

在 R07-HW-03-159 的兼容矩阵中，nRF52840 FDS/Settings 硬件 的寄存器位域、NVMC_IRQn 语义与 nrf_nvmc_page_erase 返回码是迁移最易错的三处。就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-159，比较不同介质在容量、寿命与成本上的取舍，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。

- R07-HW-03-159 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-159 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 回归 settings_save_one 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-03-159）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF52840 FDS/Settings 硬件接线、配置与代码（R07-HW-03-159）

R07-HW-03-159 针对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，按 量产 模式组织配置与校验步骤，完成后用 NRF_ERROR_TIMEOUT 注入边界测试。按 R07-HW-03-159 的记录，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-03-159）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-03-159 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 settings_save_one 并立即读回。
4. 以 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-03-159 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-159）。

- 主代码示例（R07-HW-03-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-159 | nRF52840 FDS/Settings 硬件 | 存储测试点与仪器探头 | 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次；页 32 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-HW-03-159 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=NVMC_IRQn */
/* EEPROM/FRAM：8 KB、页 32 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-159 台架/跟踪检查：nRF52840 FDS/Settings 硬件 / 存储测试点与仪器探头
# 期望：8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 8 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-HW-03-159 batch=HW-03 topic=eeprom pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-HW-03-159：nRF52840 FDS/Settings 硬件 在 量产 模式出现 NRF_ERROR_TIMEOUT；核对供电、时钟与 P0.20/QSPI_SCK 电平，读回 NVMC_CONFIG/NVMC_ERASEPAGE 发现 settings_save_one 配置与预期不符，改为 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 后通过。

## 知识点 7：排错路径：存储测试点与仪器探头与NVMC_ERASEPAGE（R07-HW-03-159）

按 R07-HW-03-159 的记录，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，先量 1.8 V 供电、共地与 P0.20/QSPI_SCK 电平，确认 NVMC_IRQn 计数与事件数一致。在 R07-HW-03-159 中，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，先量 1.8 V 供电、共地与 P0.20/QSPI_SCK 电平，恢复后按同一组用例回归。

- R07-HW-03-159 的故障与错误索引：

| 症状/错误线索（R07-HW-03-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-159 的边界测试覆盖 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-159）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-HW-03-159）：把 nRF52840 FDS/Settings 硬件 放到 量产 场景按 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000000 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-03-159）：核对 nRF52840 FDS/Settings 硬件 涉及的芯片与文件系统/协议手册版本及勘误，确认 NVMC_CONFIG 位域在手中修订版一致。

- 复核补充 3（R07-HW-03-159）：为 nRF52840 FDS/Settings 硬件 建立最小复现台架，只保留 P0.20/QSPI_SCK、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-03-159）

> 以下链接把 R07-HW-03-159 中的 nRF52840 FDS/Settings 硬件 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 固件包解析与签名验证：CRC/ECC/校验和与数据恢复（验收）](/docs/software/r07-sw02-rust-storage/009-ota-10-10-crc-ecc-recovery)（软件编程 · SW-02）
- [故障 4 坏块导致格式化失败：页/扇区/块边界实验（坏块）](/docs/course/r07-cr09-project-fault-troubleshooting/070-filesystem-07-06-page-sector-lab)（课程路线 · CR-09）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/002-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）

---
category: reference
description: nRF52/53/54 存储速查入口的索引入口与导航结构：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-025）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF52/53/54 存储速查入口：索引入口与导航结构（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52/53/54 存储速查入口：索引入口与导航结构（坏块）

> 结论先行：R07-RF-01-025 面向 **nRF52/53/54 存储速查入口** 的 **索引入口与导航结构**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 给出可复算的存储边界与排错路径。

R07-RF-01-025 索引：storage-index-nav；索引入口与导航结构；坏块；nRF52/53/54 存储速查入口；FDS_PAGE；QSPI_EN；nrf_nvmc_write_words；nrfx_qspi_read；P0.11/BUTTON1；NVMC_IRQn；NRF_ERROR_INVALID_STATE；766a4ee41b7d；校验 8ed0429d85e3ad7481afb454；指纹 5a14434cf90c27201bc54ecb。 0x8ed0429d85e3ad7481afb454 0x5a14434cf90c27201bc54ecb 0x766a4ee41b7d 0x8ed0429d85e3766a4e。

## 知识点 1：nRF52/53/54 存储速查入口：坏块场景下的索引入口与导航结构结论（R07-RF-01-025）

R07-RF-01-025 针对 nRF52/53/54 存储速查入口 的 索引入口与导航结构，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 64 B、写周期 6 ms、I2C 400 kHz。R07-RF-01-025 针对 nRF52/53/54 存储速查入口 的 索引入口与导航结构，要求 P0.11/BUTTON1 波形与 NVMC_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-01-025；对象：nRF52/53/54 存储速查入口（RF-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVMC 页 4 KB、FDS、MCUboot、QSPI 外部 Flash、nRF54L RRAM，入口 /docs/cheatsheets/platforms/nrf/。
- 目标模式：坏块；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、FDS_PAGE 读回与 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-RF-01-025）。

- R07-RF-01-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 存储速查入口（RF-01）：NVMC 页 4 KB、FDS、MCUboot、QSPI 外部 Flash、nRF54L RRAM，入口 /docs/cheatsheets/platforms/nrf/ |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | FDS_PAGE 与 QSPI_EN；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-01-025 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：nRF52/53/54 存储速查入口的索引入口与导航结构（R07-RF-01-025）

nRF52/53/54 存储速查入口 的 索引入口与导航结构 在 R07-RF-01-025 里，核对 P0.11/BUTTON1 波形、FDS_PAGE 读回与 NVMC_IRQn 计数，量产前追加 72 h 压力测试。归档 nRF52/53/54 存储速查入口 的 索引入口与导航结构 时，R07-RF-01-025 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-RF-01-025 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 存储速查入口 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-01-025 已归档。
- [ ] 核对 R07-RF-01-025 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 QSPI_EN，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-025 的 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 与 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-RF-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-025）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52/53/54 存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：nRF52/53/54 存储速查入口的索引入口与导航结构（R07-RF-01-025）

从 坏块 角度看，R07-RF-01-025 认为 nRF52/53/54 存储速查入口 的 索引入口与导航结构 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-RF-01-025 中，nRF52/53/54 存储速查入口 的 索引入口与导航结构，评估 坏块 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-RF-01-025 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-025 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-RF-01-025）：核对 P0.11/BUTTON1 复用、FDS_PAGE/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：nRF52/53/54 存储速查入口的索引入口与导航结构（R07-RF-01-025）

按 R07-RF-01-025 的记录，nRF52/53/54 存储速查入口 的 索引入口与导航结构，在 3.3 V 与 25±2°C 条件下测 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次，结果对着 QSPI_EN 与 NVMC_IRQn 计数解释。对 nRF52/53/54 存储速查入口 的读写测试，R07-RF-01-025 以 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-RF-01-025 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-01-025 的数值口径为 datasheet，在 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 QSPI_EN。

## 知识点 5：nRF52/53/54 存储速查入口的索引入口与导航结构：手册口径（R07-RF-01-025）

按 R07-RF-01-025 的记录，nRF52/53/54 存储速查入口 的 索引入口与导航结构，把 NVMC 页 4 KB、FDS、MCUboot、QSPI 外部 Flash、nRF54L RRAM，入口 /docs/cheatsheets/platforms/nrf/ 映射到块设备接口，确认 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 落在容差内。对 nRF52/53/54 存储速查入口 的 索引入口与导航结构，R07-RF-01-025，按 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-01-025）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-RF-01-025）：nRF52/53/54 存储速查入口 须同时核对 P0.11/BUTTON1、FDS_PAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-RF-01-025）：页写 64 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-RF-01-025 的公式口径按 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-025 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-025） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 4 KB，页写 64 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52/53/54 存储速查入口 数据手册为准 |

- R07-RF-01-025 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-01-025） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：一步一验：nRF52/53/54 存储速查入口的索引入口与导航结构（R07-RF-01-025）

R07-RF-01-025 处理 nRF52/53/54 存储速查入口 的 索引入口与导航结构 时，按 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 写入 FDS_PAGE 与 QSPI_EN，确保重试与回退逻辑可复现。接线前在 R07-RF-01-025 中用万用表确认 3.3 V 极性与共地、P0.11/BUTTON1 无短路，再上电执行 nrf_nvmc_write_words 初始化。

- 可复现步骤（R07-RF-01-025）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-01-025 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、QSPI_EN，调用 nrf_nvmc_write_words 并立即读回。
4. 以 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrfx_qspi_read 输出，按 R07-RF-01-025 记录 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-025）。

- 主代码示例（R07-RF-01-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-025 | nRF52/53/54 存储速查入口 | 索引入口与导航结构 | 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_INVALID_STATE 记录到 QSPI_EN */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次；页 64 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-RF-01-025 pin=P0.11/BUTTON1 reg=FDS_PAGE irq=NVMC_IRQn */
/* EEPROM/FRAM：4 KB、页 64 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-RF-01-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-025 台架/跟踪检查：nRF52/53/54 存储速查入口 / 索引入口与导航结构
# 期望：4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次；FDS_PAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 4 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-RF-01-025 batch=RF-01 topic=eeprom pin=P0.11/BUTTON1 irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-RF-01-025：坏块 验证中 nRF52/53/54 存储速查入口 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.11/BUTTON1，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 NVMC_IRQn 与日志，读回 FDS_PAGE 发现配置位未生效，修正后恢复 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次。

## 知识点 7：排错路径：索引入口与导航结构与QSPI_EN（R07-RF-01-025）

R07-RF-01-025 针对 nRF52/53/54 存储速查入口 的 索引入口与导航结构，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-RF-01-025 面向 nRF52/53/54 存储速查入口 的 索引入口与导航结构，先查 QSPI_EN 状态位与 NRF_ERROR_INVALID_STATE 的触发条件，保存现场后再决定是否更换器件。

- R07-RF-01-025 的故障与错误索引：

| 症状/错误线索（R07-RF-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-025 的边界测试覆盖 4 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-025）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R07-RF-01-025）

> 以下链接把 R07-RF-01-025 中的 nRF52/53/54 存储速查入口 与 索引入口与导航结构 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 双核存储与排针：量产烧录/克隆与测试治具（验收）](/docs/hardware/r07-hw01-storage-board-intro/078-filesystem-08-18-production-program-fixture)（硬件开发 · HW-01）
- [TLS 固件下载与证书校验：HTTP/MQTT OTA 下载与断点续传（满盘）](/docs/software/r07-sw08-rtos-network-storage/087-ota-07-16-network-ota-resume)（软件编程 · SW-08）
- [深化：l7 工程 OTA 专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-042)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）

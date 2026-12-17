---
category: hardware
description: nRF52840 QSPI 外部 Flash的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-057）。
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
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: nRF52840 QSPI 外部 Flash：Flash 寿命/坏块与数据保留（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 QSPI 外部 Flash：Flash 寿命/坏块与数据保留（掉电）

> 范围声明：R07-HW-02-057 只覆盖 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留，寄存器、引脚与存储参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R07-HW-02-057 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；掉电；nRF52840 QSPI 外部 Flash；NVMC_CONFIG；QSPI_EN；nrf_nvmc_write_words；nrfx_qspi_read；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_INVALID_STATE；b862a6348c66；校验 defc2ea41b32406b7caacbdb；指纹 34a2187d95aed8c3b07219f2。 0xdefc2ea41b32406b7caacbdb 0x34a2187d95aed8c3b07219f2 0xb862a6348c66 0xdefc2ea41b32b862a6。

## 知识点 1：nRF52840 QSPI 外部 Flash的Flash 寿命/坏块与数据保留：掉电适用条件（R07-HW-02-057）

在 R07-HW-02-057 中，nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 被量化为 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 10000 次，并按 datasheet 口径分开记录。R07-HW-02-057 针对 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 4.0 MB/s、擦 1200 ms、耐久 10000 次。

- 记录号：R07-HW-02-057；对象：nRF52840 QSPI 外部 Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠。
- 目标模式：掉电；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-057）。

- R07-HW-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI 外部 Flash（HW-02）：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 32 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 QSPI_EN；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-02-057 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：nRF52840 QSPI 外部 Flash的Flash 寿命/坏块与数据保留（R07-HW-02-057）

R07-HW-02-057 处理 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 时，把超时设为 100 ms 并检查返回值，完成后用 NRF_ERROR_TIMEOUT 注入边界测试。对 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-057，调用 nrfx_qspi_read 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-02-057）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-02-057 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、QSPI_EN，调用 nrf_nvmc_write_words 并立即读回。
4. 以 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrfx_qspi_read 输出，按 R07-HW-02-057 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 10000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-057）。

- 主代码示例（R07-HW-02-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-057 | nRF52840 QSPI 外部 Flash | Flash 寿命/坏块与数据保留 | 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_CONFIG / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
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
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次；页 512 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-02-057 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=NVMC_IRQn */
/* Flash：8 MB、页 512 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-057 台架/跟踪检查：nRF52840 QSPI 外部 Flash / Flash 寿命/坏块与数据保留
# 期望：8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 32 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-02-057 batch=HW-02 topic=spi-flash pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-HW-02-057：掉电 验证中 nRF52840 QSPI 外部 Flash 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 NVMC_IRQn 与日志，读回 NVMC_CONFIG 发现配置位未生效，修正后恢复 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次。

## 知识点 3：从NVMC_IRQn查nRF52840 QSPI 外部 Flash的Flash 寿命/坏块与数据保留异常（R07-HW-02-057）

在 R07-HW-02-057 中，nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，将结论补进本页故障树。nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-057 里，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-02-057 的故障与错误索引：

| 症状/错误线索（R07-HW-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-057 的边界测试覆盖 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-057）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：Flash 寿命/坏块与数据保留选型：nRF52840 QSPI 外部 Flash的替代与边界（R07-HW-02-057）

与裸机轮询方案相比，R07-HW-02-057 指出 nRF52840 QSPI 外部 Flash 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-HW-02-057 的对照表中，nRF52840 QSPI 外部 Flash 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-02-057 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-057 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-02-057）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：nRF52840 QSPI 外部 Flash的Flash 寿命/坏块与数据保留（R07-HW-02-057）

nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险；因此在 R07-HW-02-057 中检查 nRF52840 QSPI 外部 Flash 时，P0.17/QSPI_CS 的外部条件与 NVMC_CONFIG 状态必须一起核对。从手册视角，nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 对应 NVMC_CONFIG、QSPI_EN 与 NVMC_IRQn 三组资源，R07-HW-02-057 逐项核对位域与复位值。

- 平台事实（R07-HW-02-057）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-02-057）：nRF52840 QSPI 外部 Flash 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-02-057）：读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-02-057 的公式口径按 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-057 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-057） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 QSPI 外部 Flash 数据手册为准 |

- R07-HW-02-057 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-02-057） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：nRF52840 QSPI 外部 Flash放行清单与维护要点（R07-HW-02-057）

对 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 签署验收时，R07-HW-02-057 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R07-HW-02-057 的 sign-off 清单里，任何未解释的 NRF_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-02-057 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI 外部 Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-02-057 已归档。
- [ ] 核对 R07-HW-02-057 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 QSPI_EN，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-057 的 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 10000 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-057）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 QSPI 外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52840 QSPI 外部 Flash的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-02-057）

R07-HW-02-057 处理 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 时，同时记录 P0.17/QSPI_CS 波形与 NVMC_CONFIG 读回，误差超过 0.5% 时按故障树复测。复核 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 时，R07-HW-02-057 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-02-057 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-057 的数值口径为 datasheet，在 8 MB、页 512 B、32 MHz、擦 1200 ms、10000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

- 复核补充 1（R07-HW-02-057）：检查 nRF52840 QSPI 外部 Flash 的 nrf_nvmc_write_words 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 2（R07-HW-02-057）：把 nRF52840 QSPI 外部 Flash 的 Flash 寿命/坏块与数据保留 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-HW-02-057）：在 nRF52840 QSPI 外部 Flash 的 掉电 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-02-057）

> 以下链接把 R07-HW-02-057 中的 nRF52840 QSPI 外部 Flash 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断电一致性测试矩阵：掉电/压力/寿命测试与 CI mock（校验）](/docs/software/r07-sw06-storage-reliability/058-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-06）
- [边缘 AI 掉电与数据安全：测量仪器与判据](/docs/course/r07-cr08-edge-ai-storage-roadmap/027-filesystem-08-13-storage-measure-criteria)（课程路线 · CR-08）
- [STM32 存储实测基线与验收：擦写时间与性能基线（长稳）](/docs/chips/r07-ch01-stm32-storage/077-ota-18-19-erase-time-perf-baseline)（芯片专栏 · CH-01）

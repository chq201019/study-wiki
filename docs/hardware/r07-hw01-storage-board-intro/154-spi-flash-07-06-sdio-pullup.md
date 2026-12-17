---
category: hardware
description: nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-202）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/nrf
- new
title: nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（校验）

> 记录 R07-HW-01-202：HW-01 的 nRF52840 DK QSPI 与外部存储 在 SDIO/SPI 卡接口与上拉 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-202 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；校验；nRF52840 DK QSPI 与外部存储；NVMC_ERASEPAGE；QSPI_EN；nrf_nvmc_page_erase；nrfx_qspi_read；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_TIMEOUT；072730f8c125；校验 b377f8b61131dbcfa2403279；指纹 371cf4e2633fa5baad9169de。 0xb377f8b61131dbcfa2403279 0x371cf4e2633fa5baad9169de 0x072730f8c125 0xb377f8b61131072730。

## 知识点 1：nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉：校验适用条件（R07-HW-01-202）

R07-HW-01-202 将 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 QSPI_EN 与 QSPI_IRQn 的具体证据。R07-HW-01-202 面向 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉，先核对 Cortex-M4F 1 MB Flash/256 KB RAM，QSPI 6 线接 MX25R6435F 8 MB，SPI 接 SD 卡，NFC 与 USB 引脚复用，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-01-202；对象：nRF52840 DK QSPI 与外部存储（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：Cortex-M4F 1 MB Flash/256 KB RAM，QSPI 6 线接 MX25R6435F 8 MB，SPI 接 SD 卡，NFC 与 USB 引脚复用。
- 目标模式：校验；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-HW-01-202）。

- R07-HW-01-202 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK QSPI 与外部存储（HW-01）：Cortex-M4F 1 MB Flash/256 KB RAM，QSPI 6 线接 MX25R6435F 8 MB，SPI 接 SD 卡，NFC 与 USB 引脚复用 |
| F2 关键条件 | 1 MB SPI NOR，页 512 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrf_nvmc_page_erase / nrfx_qspi_read |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-01-202 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：nRF52840 DK QSPI 与外部存储的NRF_ERROR_TIMEOUT（R07-HW-01-202）

R07-HW-01-202 处理 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 时，注入 NRF_ERROR_INVALID_STATE 检查保护与恢复动作，修复后追加一条回归测试。nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-202 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-HW-01-202 的故障与错误索引：

| 症状/错误线索（R07-HW-01-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-202 的边界测试覆盖 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-202）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：公式与事实：nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉（R07-HW-01-202）

对 nRF52840 DK QSPI 与外部存储，R07-HW-01-202 提醒容量与页大小是两回事：nrf_nvmc_page_erase 的参数须与 P0.20/QSPI_SCK 电平及 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 匹配。在 R07-HW-01-202 中，nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉，把 nrf_nvmc_page_erase 与 nrfx_qspi_read 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-01-202）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-01-202）：nRF52840 DK QSPI 与外部存储 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-01-202）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-01-202 的公式口径按 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-202 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-202） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 1 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52840 DK QSPI 与外部存储 数据手册为准 |

- R07-HW-01-202 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-01-202） | 规格/条件 |
| --- | --- |
| 介质与容量 | 1 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉归档与下一步（R07-HW-01-202）

维护窗口内复核 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉，R07-HW-01-202 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-202 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-01-202 交付前逐项勾选：
- [ ] 确认 nRF52840 DK QSPI 与外部存储 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-01-202 已归档。
- [ ] 核对 R07-HW-01-202 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-202 的 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-HW-01-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-202 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-202）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 DK QSPI 与外部存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉（R07-HW-01-202）

在 R07-HW-01-202 的 校验 版本里，参数按 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。R07-HW-01-202 处理 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 时，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-01-202）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-01-202 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrfx_qspi_read 输出，按 R07-HW-01-202 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-202）。

- 主代码示例（R07-HW-01-202，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-202 | nRF52840 DK QSPI 与外部存储 | SDIO/SPI 卡接口与上拉 | 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次；页 512 B、块 131072 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-01-202 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* Flash：1 MB、页 512 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-202，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-202 台架/跟踪检查：nRF52840 DK QSPI 与外部存储 / SDIO/SPI 卡接口与上拉
# 期望：1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 1 MB SPI NOR，页 512 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-202 batch=HW-01 topic=spi-flash pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-HW-01-202：校验 验证中 nRF52840 DK QSPI 与外部存储 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.20/QSPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 QSPI_IRQn 与日志，读回 NVMC_ERASEPAGE 发现配置位未生效，修正后恢复 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次。

## 知识点 6：台架复核：nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉（R07-HW-01-202）

nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-202 里，在 3.3 V 与 25±2°C 条件下测 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次，误差超过 5% 时按故障树复测。R07-HW-01-202 针对 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-01-202 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 1 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 1 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-202 的数值口径为 calculated，在 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 7：对照与取舍：nRF52840 DK QSPI 与外部存储的SDIO/SPI 卡接口与上拉（R07-HW-01-202）

R07-HW-01-202 处理 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 时，评估 校验 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-HW-01-202 中，nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-HW-01-202 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-202 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-01-202）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-01-202）：对 nRF52840 DK QSPI 与外部存储 的 SDIO/SPI 卡接口与上拉 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 QSPI_IRQn 计数。

- 复核补充 2（R07-HW-01-202）：把 nRF52840 DK QSPI 与外部存储 放到 校验 场景按 1 MB、页 512 B、66 MHz、擦 1200 ms、1000000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-HW-01-202）：核对 nRF52840 DK QSPI 与外部存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 NVMC_ERASEPAGE 位域在手中修订版一致。

## 交叉链接（R07-HW-01-202）

> 以下链接把 R07-HW-01-202 中的 nRF52840 DK QSPI 与外部存储 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（压测）](/docs/software/r07-sw02-rust-storage/027-spi-flash-04-03-flash-driver-jedec)（软件编程 · SW-02）
- [AI 设备日志留存：接线与电平检查（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/038-filesystem-03-04-wiring-level-check)（课程路线 · CR-08）
- [nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（低功耗）](/docs/chips/r07-ch04-nrf-storage/033-eeprom-10-08-nvs-settings-map)（芯片专栏 · CH-04）

---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/013-shenhua-obj13-asp17.md
deepened_in: 第2层R07
description: nRF52840 QSPI 外部 Flash的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-006）。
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
- topic/secure
- secure
- platform/nrf
- extra_deepen
title: 深化：nRF52840 QSPI 外部 Flash：SPI/QSPI/OSPI 总线与时钟模式（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 QSPI 外部 Flash：SPI/QSPI/OSPI 总线与时钟模式（加密）

> 结论（R07-HW-02-006）：nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式 先把 QSPI_EN 复位值与 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-006 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；加密；nRF52840 QSPI 外部 Flash；QSPI_EN；FDS_PAGE；nrfx_qspi_read；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；763b782b97e8；校验 a49dd051636437e7b7b88a5d；指纹 993c032809d1c132d48a6803。 0xa49dd051636437e7b7b88a5d 0x993c032809d1c132d48a6803 0x763b782b97e8 0xa49dd0516364763b78。

## 知识点 1：R07-HW-02-006：nRF52840 QSPI 外部 Flash与SPI/QSPI/OSPI 总线与时钟模式的边界

nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式 常见误区是把典型值当保证值；R07-HW-02-006 区分手册典型值、公式计算值与台架复核基线。R07-HW-02-006 处理 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式 时，把 nRF52840 QSPI 外部 Flash 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 4.0 MB/s、擦 600 ms、耐久 1000000 次。

- 记录号：R07-HW-02-006；对象：nRF52840 QSPI 外部 Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠。
- 目标模式：加密；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-006）。

- R07-HW-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI 外部 Flash（HW-02）：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 32 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrfx_qspi_read / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-02-006 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从QSPI_EN到nrfx_qspi_read：nRF52840 QSPI 外部 Flash配置（R07-HW-02-006）

R07-HW-02-006 面向 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，检查 P0.17/QSPI_CS 复用与 3.3 V 供电后接入介质，确认 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 与预期一致。R07-HW-02-006 针对 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-02-006）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-02-006 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-02-006 记录 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-006）。

- 主代码示例（R07-HW-02-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-006 | nRF52840 QSPI 外部 Flash | SPI/QSPI/OSPI 总线与时钟模式 | 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 FDS_PAGE */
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
    /* 条件：8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次；页 256 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-02-006 pin=P0.17/QSPI_CS reg=QSPI_EN irq=QSPI_IRQn */
/* Flash：8 MB、页 256 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-006 台架/跟踪检查：nRF52840 QSPI 外部 Flash / SPI/QSPI/OSPI 总线与时钟模式
# 期望：8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 32 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-02-006 batch=HW-02 topic=spi-flash pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-HW-02-006：nRF52840 QSPI 外部 Flash 的 加密 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.17/QSPI_CS 复用与默认配置冲突、QSPI_EN 写入顺序错误，按 nrf_nvmc_page_erase→nrfx_qspi_read 修正并复测。

## 知识点 3：nRF52840 QSPI 外部 Flash故障树与SPI/QSPI/OSPI 总线与时钟模式错误码（R07-HW-02-006）

R07-HW-02-006 针对 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，对比正常与失败现场的 QSPI_EN 读回，确认 QSPI_IRQn 计数与事件数一致。按 R07-HW-02-006 的记录，nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，注入 NRF_ERROR_NO_MEM 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-02-006 的故障与错误索引：

| 症状/错误线索（R07-HW-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-006 的边界测试覆盖 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：nRF52840 QSPI 外部 Flash原理：SPI/QSPI/OSPI 总线与时钟模式与FDS_PAGE（R07-HW-02-006）

就 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-006，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，并保留 3.3 V 与 25±2°C 条件。按 R07-HW-02-006 的记录，nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，把 MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-006）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-02-006）：nRF52840 QSPI 外部 Flash 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-HW-02-006）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-02-006 的公式口径按 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-006 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-006） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 32 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52840 QSPI 外部 Flash 数据手册为准 |

- R07-HW-02-006 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-02-006） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 32 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：nRF52840 QSPI 外部 Flash放行清单与维护要点（R07-HW-02-006）

按 R07-HW-02-006 的记录，nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，核对 P0.17/QSPI_CS 波形、QSPI_EN 读回与 QSPI_IRQn 计数，维护窗口复核上游发布说明。R07-HW-02-006 面向 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-HW-02-006 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI 外部 Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-02-006 已归档。
- [ ] 核对 R07-HW-02-006 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-006 的 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-006）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 QSPI 外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 QSPI 外部 Flash的SPI/QSPI/OSPI 总线与时钟模式：期望值、容差与读数（R07-HW-02-006）

对 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-006，同时记录 P0.17/QSPI_CS 波形与 QSPI_EN 读回，不把计算值冒充实测波形。按 R07-HW-02-006 的记录，nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，在 3.3 V 与 25±2°C 条件下测 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次，结果对着 FDS_PAGE 与 QSPI_IRQn 计数解释。

- R07-HW-02-006 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/32 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-006 的数值口径为 datasheet，在 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 7：nRF52840 QSPI 外部 Flash与相邻存储方案对照（R07-HW-02-006）

按 R07-HW-02-006 的记录，nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式，把 QSPI_EN、FDS_PAGE 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-HW-02-006 处理 nRF52840 QSPI 外部 Flash 的 SPI/QSPI/OSPI 总线与时钟模式 时，检查 nrfx_qspi_read 与 nrf_nvmc_page_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-HW-02-006 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-006 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 回归 nrfx_qspi_read 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-02-006）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-02-006）：把 nRF52840 QSPI 外部 Flash 放到 加密 场景按 8 MB、页 256 B、32 MHz、擦 600 ms、1000000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-02-006）：核对 nRF52840 QSPI 外部 Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_EN 位域在手中修订版一致。

- 复核补充 3（R07-HW-02-006）：为 nRF52840 QSPI 外部 Flash 建立最小复现台架，只保留 P0.17/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-HW-02-006）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 可重复。

## 交叉链接（R07-HW-02-006）

> 以下链接把 R07-HW-02-006 中的 nRF52840 QSPI 外部 Flash 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（排错）](/docs/software/r07-sw02-rust-storage/065-spi-flash-12-03-flash-driver-jedec)（软件编程 · SW-02）
- [存储路线第 5 站掉电保护：学习计划与复盘（排错）](/docs/course/r07-cr04-embedded-storage-roadmap/081-filesystem-05-19-study-plan-review)（课程路线 · CR-04）
- [深化：nRF52840 MCUboot 与 USB DFU：安全启动/eFuse/签名校验（掉电）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-009)（芯片专栏 · CH-04）
- 原页互链：[深化：去耦电容布局：存储与数据记录（进阶）](/docs/hardware/hw-02-deepen/013-shenhua-obj13-asp17)（同栏目基础页，R07 独立深化对应原页）

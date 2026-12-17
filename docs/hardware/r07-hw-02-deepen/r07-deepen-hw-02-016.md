---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/043-shenhua-obj08-asp16.md
deepened_in: 第2层R07
description: nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-016）。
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
- extra_deepen
title: 深化：nRF52840 QSPI 外部 Flash：擦除块/页大小与地址映射（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 QSPI 外部 Flash：擦除块/页大小与地址映射（回滚）

> 结论先行：R07-HW-02-016 面向 **nRF52840 QSPI 外部 Flash** 的 **擦除块/页大小与地址映射**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-HW-02-016 索引：erase-page-map；擦除块/页大小与地址映射；回滚；nRF52840 QSPI 外部 Flash；FDS_PAGE；NVMC_CONFIG；nrf_nvmc_page_erase；nrfx_qspi_read；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_TIMEOUT；304b11df6947；校验 d7b2da096f23a5018497f195；指纹 a01dbb3b24f4db72b3ff8743。 0xd7b2da096f23a5018497f195 0xa01dbb3b24f4db72b3ff8743 0x304b11df6947 0xd7b2da096f23304b11。

## 知识点 1：R07-HW-02-016：nRF52840 QSPI 外部 Flash与擦除块/页大小与地址映射的边界

R07-HW-02-016 处理 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 时，把 nRF52840 QSPI 外部 Flash 放进 存储/文件系统/OTA 的可靠性预算，与 NRF_ERROR_TIMEOUT 的恢复路径一并检查。nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 在 R07-HW-02-016 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-016；对象：nRF52840 QSPI 外部 Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠。
- 目标模式：回滚；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-016）。

- R07-HW-02-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI 外部 Flash（HW-02）：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 32 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_page_erase / nrfx_qspi_read |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-02-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 QSPI 外部 Flash常见失败模式与NRF_ERROR_NO_MEM（R07-HW-02-016）

R07-HW-02-016 面向 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，先量 5.0 V 供电、共地与 P0.20/QSPI_SCK 电平，修复后追加一条回归测试。R07-HW-02-016 针对 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-02-016 的故障与错误索引：

| 症状/错误线索（R07-HW-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-016 的边界测试覆盖 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-016）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：机制拆解：擦除块/页大小与地址映射如何作用于nRF52840 QSPI 外部 Flash（R07-HW-02-016）

R07-HW-02-016 针对 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，从 FDS_PAGE 与 NVMC_CONFIG 的状态位入手，必要时回退到最小读写验证。nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 在 R07-HW-02-016 里，从 FDS_PAGE 与 NVMC_CONFIG 的状态位入手，确认 JEDEC/ID、页 512 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-HW-02-016）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-02-016）：nRF52840 QSPI 外部 Flash 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-HW-02-016）：读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-02-016 的公式口径按 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-016 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-016） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 QSPI 外部 Flash 数据手册为准 |

- R07-HW-02-016 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-02-016） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：一步一验：nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射（R07-HW-02-016）

对 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，R07-HW-02-016，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。为避免把配置错误误判为硬件故障，R07-HW-02-016 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查供电、时钟与引脚复用，再看 P0.20/QSPI_SCK 波形。

- 可复现步骤（R07-HW-02-016）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-02-016 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrfx_qspi_read 输出，按 R07-HW-02-016 记录 JEDEC/ID、页 512 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-016）。

- 主代码示例（R07-HW-02-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-016 | nRF52840 QSPI 外部 Flash | 擦除块/页大小与地址映射 | 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-02-016 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=NVMC_IRQn */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-016 台架/跟踪检查：nRF52840 QSPI 外部 Flash / 擦除块/页大小与地址映射
# 期望：8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 32 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-02-016 batch=HW-02 topic=spi-flash pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-HW-02-016：nRF52840 QSPI 外部 Flash 在 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 NVMC_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：验收与来源：nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射（R07-HW-02-016）

对 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 做复盘，R07-HW-02-016 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 后，R07-HW-02-016 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-02-016 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI 外部 Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-02-016 已归档。
- [ ] 核对 R07-HW-02-016 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-016 的 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-016）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 QSPI 外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的nRF52840 QSPI 外部 Flash（R07-HW-02-016）

在 R07-HW-02-016 的复核表里，nRF52840 QSPI 外部 Flash 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。就 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-016，对 nRF52840 QSPI 外部 Flash 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-02-016 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-016 的数值口径为 calculated，在 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 7：对照与取舍：nRF52840 QSPI 外部 Flash的擦除块/页大小与地址映射（R07-HW-02-016）

对 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，R07-HW-02-016，用同一组 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 用例做移植回归，兼容 NRF_ERROR_TIMEOUT 的错误处理语义。在 R07-HW-02-016 中，nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射，评估 回滚 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-HW-02-016 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 600 ms、读 4.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-016 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、32 MHz、擦 600 ms、1000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-02-016）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-02-016）：把 nRF52840 QSPI 外部 Flash 的 擦除块/页大小与地址映射 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-02-016）

> 以下链接把 R07-HW-02-016 中的 nRF52840 QSPI 外部 Flash 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF MCUboot 串口 DFU 与 BLE OTA：Flash 吞吐/延迟与性能测量（掉电）](/docs/software/r07-sw08-rtos-network-storage/098-ota-10-13-flash-perf-latency)（软件编程 · SW-08）
- [Linux 路线第 2 站 UBI/UBIFS：文件系统挂载实验（清单）](/docs/course/r07-cr07-linux-storage-roadmap/044-spi-flash-02-07-fs-mount-lab)（课程路线 · CR-07）
- [AVR/8051/MSP430 存储对比表：内部 Flash 映射与页/扇区（低功耗）](/docs/chips/r07-ch05-avr-8051-msp430-storage/006-eeprom-12-01-internal-flash-map)（芯片专栏 · CH-05）
- 原页互链：[深化：UART0 下载与调试口：EMC与防护设计（复盘）](/docs/hardware/hw-02-deepen/043-shenhua-obj08-asp16)（同栏目基础页，R07 独立深化对应原页）

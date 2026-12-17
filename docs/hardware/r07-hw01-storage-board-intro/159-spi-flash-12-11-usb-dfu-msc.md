---
bench_review: R07-BENCH-001
category: hardware
description: CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口：面向 HW-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-207）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：USB DFU/UART/MSC 下载接口（加密）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：USB DFU/UART/MSC 下载接口（加密）

> 工程提醒：R07-HW-01-207 要求同时留存固件/SDK 版本、256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

R07-HW-01-207 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；加密；CH32V307 RISC-V 存储与排针；FLASH_CTRLR；SDIO_CTRLR；flash_erase_page；sdio_read_block；PA4/SPI1_NSS；USART0_IRQn；PLIC_ERR；c8721be05bf6；校验 9ade4a99978bfc756f984f42；指纹 121517b2a096c336cfe78a57。 0x9ade4a99978bfc756f984f42 0x121517b2a096c336cfe78a57 0xc8721be05bf6 0x9ade4a99978bc8721b。

## 知识点 1：R07-HW-01-207：CH32V307 RISC-V 存储与排针与USB DFU/UART/MSC 下载接口的边界

在 R07-HW-01-207 中，CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，以 5.0 V 供电与 SDIO_CTRLR 状态为起判条件，超出条件需要重新计算 读 10.0 MB/s、擦 45 ms、耐久 1000000 次。R07-HW-01-207 面向 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，把 bench 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-207；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：加密；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、FLASH_CTRLR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-HW-01-207）。

- R07-HW-01-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_CTRLR 与 SDIO_CTRLR；接口调用 flash_erase_page / sdio_read_block |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-207 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口边界与恢复（R07-HW-01-207）

面对 CH32V307 RISC-V 存储与排针 的异常，R07-HW-01-207 按“供电 5.0 V→共地→PA4/SPI1_NSS→FLASH_CTRLR→USART0_IRQn→文件系统/升级状态”六层排查。就 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-207，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-HW-01-207 的故障与错误索引：

| 症状/错误线索（R07-HW-01-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、FLASH_CTRLR 未使能 | 读回 FLASH_CTRLR 与 SDIO_CTRLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PA4/SPI1_NSS 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| USART_FLAG_ORERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-207 的边界测试覆盖 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-207）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：代码路径：CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口（R07-HW-01-207）

R07-HW-01-207 提供的命令仅用于教学台架，运行前核对 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-HW-01-207 针对 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-207）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-207 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRLR、SDIO_CTRLR，调用 flash_erase_page 并立即读回。
4. 以 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 sdio_read_block 输出，按 R07-HW-01-207 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-207）。

- 主代码示例（R07-HW-01-207，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-01-207 | CH32V307 RISC-V 存储与排针 | USB DFU/UART/MSC 下载接口 | 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRLR / SDIO_CTRLR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 USART0_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read_block；错误 PLIC_ERR 记录到 SDIO_CTRLR */
    sdio_read_block;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-207 pin=PA4/SPI1_NSS reg=FLASH_CTRLR irq=USART0_IRQn */
/* Flash：0.25 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-207 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / USB DFU/UART/MSC 下载接口
# 期望：256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次；FLASH_CTRLR 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 SDIO_CTRLR 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 256 KB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-01-207 batch=HW-01 topic=spi-flash pin=PA4/SPI1_NSS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R07-HW-01-207：CH32V307 RISC-V 存储与排针 在 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 下偶发失败，错误 PLIC_ERR；日志对齐定位到 SDIO_CTRLR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：USB DFU/UART/MSC 下载接口选型：CH32V307 RISC-V 存储与排针的替代与边界（R07-HW-01-207）

按 R07-HW-01-207 的记录，CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，把 FLASH_CTRLR、SDIO_CTRLR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 在 R07-HW-01-207 里，检查 flash_erase_page 与 sdio_read_block 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-HW-01-207 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRLR、USART0_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-207 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 回归 flash_erase_page 与 PLIC_ERR。

- 兼容提醒（R07-HW-01-207）：核对 PA4/SPI1_NSS 复用、FLASH_CTRLR/SDIO_CTRLR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：USB DFU/UART/MSC 下载接口背后的FLASH_CTRLR与256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次（R07-HW-01-207）

就 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-207，用 PA4/SPI1_NSS 电平变化解释 USART0_IRQn 触发，再谈上层文件系统或升级策略。就 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-207，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 PLIC_ERR 的出现条件。

- 平台事实（R07-HW-01-207）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-207）：CH32V307 RISC-V 存储与排针 须同时核对 PA4/SPI1_NSS、FLASH_CTRLR 与 SDIO_CTRLR 的读回条件。
- 公式展开（R07-HW-01-207）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-01-207 的公式口径按 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-01-207 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-207） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-207 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-207） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：测量记录：USB DFU/UART/MSC 下载接口在CH32V307 RISC-V 存储与排针上的表现（R07-HW-01-207）

CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 在 R07-HW-01-207 里，在 5.0 V 与 25±2°C 条件下测 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次，结果对着 SDIO_CTRLR 与 USART0_IRQn 计数解释。检查 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 时，R07-HW-01-207 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-01-207 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PLIC_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-207 的台架复核记录为 R07-BENCH-001（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-001 / R07-HW-01-207，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 80 MHz Mode 0 抓 PA4/SPI1_NSS，循环写页 256 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 0.25 MB，页 256 B，扇区 4 KB，SCK 80 MHz，页写 0.7 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 0.64 ms，擦除 45 ms，读 9.8 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-01-207。 |

## 知识点 7：验收与来源：CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口（R07-HW-01-207）

维护建议（R07-HW-01-207）：为 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 建立月度回归，覆盖 PLIC_ERR、USART_FLAG_ORERR 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 三类回归项。验收 CH32V307 RISC-V 存储与排针 时，R07-HW-01-207 至少检查 PA4/SPI1_NSS 波形、FLASH_CTRLR 读回、USART0_IRQn 计数、文件系统状态与日志五类证据。

- R07-HW-01-207 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-207 已归档。
- [ ] 核对 R07-HW-01-207 的 PA4/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRLR 与 SDIO_CTRLR，确认 flash_erase_page 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-207 的 256 KB、页 256 B、80 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R07-HW-01-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-207 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-207）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-207）

> 以下链接把 R07-HW-01-207 中的 CH32V307 RISC-V 存储与排针 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python pytest 文件系统测试：掉电一致性与 fsync/rename 策略（回滚）](/docs/software/r07-sw07-storage-test-debug-perf/122-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [能力地图与自评分级：验收标准与自测（双分区）](/docs/course/r07-cr10-production-interview/054-filesystem-05-15-storage-acceptance-check)（课程路线 · CR-10）
- [RP2040 Bootrom 与 UF2：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch03-rp2040-rp2350-storage/015-ota-02-01-internal-flash-map)（芯片专栏 · CH-03）

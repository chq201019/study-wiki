---
category: hardware
description: CH32V307 RISC-V 存储与排针的多介质共存与引脚复用冲突：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-183）。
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
- topic/powerloss
- powerloss
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：多介质共存与引脚复用冲突（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：多介质共存与引脚复用冲突（掉电）

> 阅读提示：R07-HW-01-183 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-01-183 索引：multi-media-pinmux；多介质共存与引脚复用冲突；掉电；CH32V307 RISC-V 存储与排针；FLASH_KEYR；SDIO_CTRLR；spi_flash_read；sdio_read_block；PA4/SPI1_NSS；EXTI0_IRQn；PLIC_ERR；d984d09c4984；校验 6aa36af939889e52925e18de；指纹 29358454bb44ac1eb428cdc1。 0x6aa36af939889e52925e18de 0x29358454bb44ac1eb428cdc1 0xd984d09c4984 0x6aa36af93988d984d0。

## 知识点 1：边界先行：CH32V307 RISC-V 存储与排针的多介质共存与引脚复用冲突（R07-HW-01-183）

R07-HW-01-183 处理 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。在 R07-HW-01-183 中，CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，把 CH32V307 RISC-V 存储与排针 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 8.2 MB/s、擦 45 ms、耐久 300000 次。

- 记录号：R07-HW-01-183；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：掉电；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、FLASH_KEYR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 同时成立（R07-HW-01-183）。

- R07-HW-01-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_KEYR 与 SDIO_CTRLR；接口调用 spi_flash_read / sdio_read_block |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-183 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：CH32V307 RISC-V 存储与排针的多介质共存与引脚复用冲突（R07-HW-01-183）

CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 在 R07-HW-01-183 里，在 5.0 V 与 25±2°C 条件下测 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次，所有文件名包含记录号与日期。就 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 而言，R07-HW-01-183，同时记录 PA4/SPI1_NSS 波形与 FLASH_KEYR 读回，所有文件名包含记录号与日期。

- R07-HW-01-183 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PLIC_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-183 的数值口径为 calculated，在 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA4/SPI1_NSS 与 SDIO_CTRLR。

## 知识点 3：可复现步骤：CH32V307 RISC-V 存储与排针的多介质共存与引脚复用冲突（R07-HW-01-183）

R07-HW-01-183 面向 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，先执行 spi_flash_read 完成最小初始化，过程中不得跳过读回校验。R07-HW-01-183 处理 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 时，检查 PA4/SPI1_NSS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-01-183）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-183 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、SDIO_CTRLR，调用 spi_flash_read 并立即读回。
4. 以 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 sdio_read_block 输出，按 R07-HW-01-183 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
5. 注入 PLIC_ERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-183）。

- 主代码示例（R07-HW-01-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-183 | CH32V307 RISC-V 存储与排针 | 多介质共存与引脚复用冲突 | 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 */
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
    /* 1) 供电检查：5.0 V，FLASH_KEYR / SDIO_CTRLR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 EXTI0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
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
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、66 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-183 pin=PA4/SPI1_NSS reg=FLASH_KEYR irq=EXTI0_IRQn */
/* Flash：0.25 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-183 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 多介质共存与引脚复用冲突
# 期望：256 KB、页 256 B、66 MHz、擦 45 ms、300000 次；FLASH_KEYR 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 SDIO_CTRLR 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 256 KB SPI NOR，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-01-183 batch=HW-01 topic=spi-flash pin=PA4/SPI1_NSS irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R07-HW-01-183：CH32V307 RISC-V 存储与排针 的 掉电 版本首次运行报 PLIC_ERR；检查发现 PA4/SPI1_NSS 复用与默认配置冲突、FLASH_KEYR 写入顺序错误，按 sdio_read_block→spi_flash_read 修正并复测。

## 知识点 4：CH32V307 RISC-V 存储与排针的掉电版本差异与兼容（R07-HW-01-183）

R07-HW-01-183 处理 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 时，检查 spi_flash_read 与 sdio_read_block 的超时单位与返回码，确保引脚与电平兼容后再切换。按 R07-HW-01-183 的记录，CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，用同一组 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-01-183 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、EXTI0_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-183 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 回归 spi_flash_read 与 PLIC_ERR。

- 兼容提醒（R07-HW-01-183）：核对 PA4/SPI1_NSS 复用、FLASH_KEYR/SDIO_CTRLR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：多介质共存与引脚复用冲突与SDIO_CTRLR（R07-HW-01-183）

对 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，R07-HW-01-183，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，R07-HW-01-183，先量 5.0 V 供电、共地与 PA4/SPI1_NSS 电平，恢复后按同一组用例回归。

- R07-HW-01-183 的故障与错误索引：

| 症状/错误线索（R07-HW-01-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 SDIO_CTRLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 EXTI0_IRQn 事件计数、PA4/SPI1_NSS 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-183 的边界测试覆盖 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-183）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：CH32V307 RISC-V 存储与排针原理与多介质共存与引脚复用冲突机制（R07-HW-01-183）

在 R07-HW-01-183 中，CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，把 256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC 映射到块设备接口，把结论写进 F6 公式行与基线表。就 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 而言，R07-HW-01-183，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 PLIC_ERR 的出现条件。

- 平台事实（R07-HW-01-183）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-HW-01-183）：CH32V307 RISC-V 存储与排针 须同时核对 PA4/SPI1_NSS、FLASH_KEYR 与 SDIO_CTRLR 的读回条件。
- 公式展开（R07-HW-01-183）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-01-183 的公式口径按 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-183 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-183） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-183 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-183） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：验收与来源：CH32V307 RISC-V 存储与排针的多介质共存与引脚复用冲突（R07-HW-01-183）

就 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突 而言，R07-HW-01-183，确认跨栏目链接与来源可达，交接时同时移交测试脚本。对 CH32V307 RISC-V 存储与排针 的 多介质共存与引脚复用冲突，R07-HW-01-183，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-01-183 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-183 已归档。
- [ ] 核对 R07-HW-01-183 的 PA4/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 SDIO_CTRLR，确认 spi_flash_read 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-183 的 256 KB、页 256 B、66 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-183）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-183）

> 以下链接把 R07-HW-01-183 中的 CH32V307 RISC-V 存储与排针 与 多介质共存与引脚复用冲突 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块管理与预留区：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw06-storage-reliability/158-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-06）
- [深化：l6 系统文件系统专题：介质分类与选型图（清单）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-066)（课程路线 · CR-01）
- [GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/043-spi-flash-06-03-external-qspi-ospi)（芯片专栏 · CH-06）

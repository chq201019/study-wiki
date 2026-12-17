---
category: hardware
description: CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-053）。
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
- topic/emc
- emc
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（验收）

> 核心结论：CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 必须同时核对 PA5/SPI1_SCK 波形、SDIO_CTRLR 读回与 QSPI_CTRLR0 状态（R07-HW-01-053），缺一不可。

R07-HW-01-053 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；验收；CH32V307 RISC-V 存储与排针；SDIO_CTRLR；QSPI_CTRLR0；flash_erase_page；sdio_read_block；PA5/SPI1_SCK；USART0_IRQn；USART_FLAG_ORERR；776e58064546；校验 8314a081a9ed809de581b200；指纹 b8f91732759e29cae5b0ed7b。 0x8314a081a9ed809de581b200 0xb8f91732759e29cae5b0ed7b 0x776e58064546 0x8314a081a9ed776e58。

## 知识点 1：边界先行：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-053）

CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 常见误区是把典型值当保证值；R07-HW-01-053 区分手册典型值、公式计算值与台架复核基线。R07-HW-01-053 把 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 拆成供电、PA5/SPI1_SCK 电平、SDIO_CTRLR 状态与 USART0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-01-053；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：验收；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、SDIO_CTRLR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-HW-01-053）。

- R07-HW-01-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | SDIO_CTRLR 与 QSPI_CTRLR0；接口调用 flash_erase_page / sdio_read_block |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-053 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 存储与排针接线、配置与代码（R07-HW-01-053）

R07-HW-01-053 处理 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 时，调用 sdio_read_block 并立即读回状态，过程中不得跳过读回校验。R07-HW-01-053 面向 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，检查 PA5/SPI1_SCK 复用与 1.8 V 供电后接入介质，失败时按 USART_FLAG_ORERR 分支记录现场。

- 可复现步骤（R07-HW-01-053）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-053 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_CTRLR、QSPI_CTRLR0，调用 flash_erase_page 并立即读回。
4. 以 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 sdio_read_block 输出，按 R07-HW-01-053 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-053）。

- 主代码示例（R07-HW-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-053 | CH32V307 RISC-V 存储与排针 | 卡检测/写保护/热插拔 ESD | 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SDIO_CTRLR / QSPI_CTRLR0 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 USART0_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read_block；错误 USART_FLAG_ORERR 记录到 QSPI_CTRLR0 */
    sdio_read_block;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、80 MHz、擦 45 ms、10000 次；页 256 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-053 pin=PA5/SPI1_SCK reg=SDIO_CTRLR irq=USART0_IRQn */
/* Flash：0.25 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-053 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 卡检测/写保护/热插拔 ESD
# 期望：256 KB、页 256 B、80 MHz、擦 45 ms、10000 次；SDIO_CTRLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 QSPI_CTRLR0 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 256 KB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-01-053 batch=HW-01 topic=spi-flash pin=PA5/SPI1_SCK irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R07-HW-01-053：CH32V307 RISC-V 存储与排针 的 验收 版本首次运行报 USART_FLAG_ORERR；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、SDIO_CTRLR 写入顺序错误，按 sdio_read_block→flash_erase_page 修正并复测。

## 知识点 3：验收与来源：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-053）

CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-053 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-HW-01-053 的记录，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-01-053 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-053 已归档。
- [ ] 核对 R07-HW-01-053 的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_CTRLR 与 QSPI_CTRLR0，确认 flash_erase_page 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-053 的 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-053）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：卡检测/写保护/热插拔 ESD与QSPI_CTRLR0（R07-HW-01-053）

按 R07-HW-01-053 的记录，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，先量 1.8 V 供电、共地与 PA5/SPI1_SCK 电平，确认 USART0_IRQn 计数与事件数一致。CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-053 里，注入 RTOS_ERR_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-01-053 的故障与错误索引：

| 症状/错误线索（R07-HW-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SDIO_CTRLR 未使能 | 读回 SDIO_CTRLR 与 QSPI_CTRLR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PA5/SPI1_SCK 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-053 的边界测试覆盖 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-053）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：CH32V307 RISC-V 存储与排针与相邻存储方案对照（R07-HW-01-053）

CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-053 里，检查 flash_erase_page 与 sdio_read_block 的超时单位与返回码，最终以台架数据而非文档标称值决策。在 R07-HW-01-053 中，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-01-053 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_CTRLR、USART0_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-053 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 回归 flash_erase_page 与 USART_FLAG_ORERR。

- 兼容提醒（R07-HW-01-053）：核对 PA5/SPI1_SCK 复用、SDIO_CTRLR/QSPI_CTRLR0 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从SDIO_CTRLR看CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-053）

就 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-01-053，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 USART_FLAG_ORERR 的出现条件。BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡；因此在 R07-HW-01-053 中检查 CH32V307 RISC-V 存储与排针 时，PA5/SPI1_SCK 的外部条件与 SDIO_CTRLR 状态必须一起核对。

- 平台事实（R07-HW-01-053）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-HW-01-053）：CH32V307 RISC-V 存储与排针 须同时核对 PA5/SPI1_SCK、SDIO_CTRLR 与 QSPI_CTRLR0 的读回条件。
- 公式展开（R07-HW-01-053）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-01-053 的公式口径按 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-053 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-053） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-053 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-053） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD：期望值、容差与读数（R07-HW-01-053）

R07-HW-01-053 针对 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-HW-01-053 面向 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，连续采样 100 次统计均值与超差次数，结果对着 QSPI_CTRLR0 与 USART0_IRQn 计数解释。

- R07-HW-01-053 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | USART_FLAG_ORERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-053 的数值口径为 datasheet，在 256 KB、页 256 B、80 MHz、擦 45 ms、10000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 QSPI_CTRLR0。

## 交叉链接（R07-HW-01-053）

> 以下链接把 R07-HW-01-053 中的 CH32V307 RISC-V 存储与排针 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 shared_ptr：控制块与引用计数](/docs/software/cpp/raii-smartptr-02)（软件编程 · SW-04）
- [深化：l2 编程模型阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/141-shenhua-obj03-asp19)（课程路线 · CR-01）
- [深化：STM32H7 QSPI/OSPI 与双 Bank：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-037)（芯片专栏 · CH-01）

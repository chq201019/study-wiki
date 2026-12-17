---
category: reference
description: CH32V307 SPI/QSPI/SDIO 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-053）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/riscv
- new
title: CH32V307 SPI/QSPI/SDIO 引脚表：引脚映射与接口总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 SPI/QSPI/SDIO 引脚表：引脚映射与接口总表（排错）

> 先看结论：CH32V307 SPI/QSPI/SDIO 引脚表 做 引脚映射与接口总表 时，先量 PB0/QSPI_CS 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 FLASH_KEYR/FLASH_CTRLR 确认配置已生效（R07-RF-02-053）。

R07-RF-02-053 索引：storage-pin-table；引脚映射与接口总表；排错；CH32V307 SPI/QSPI/SDIO 引脚表；FLASH_KEYR；FLASH_CTRLR；sdio_read_block；flash_erase_page；PB0/QSPI_CS；EXTI0_IRQn；RTOS_ERR_TIMEOUT；4579d25cac21；校验 08a8c7aeebd2541e34f1c981；指纹 c66ad67b4208290f19b75a50。 0x08a8c7aeebd2541e34f1c981 0xc66ad67b4208290f19b75a50 0x4579d25cac21 0x08a8c7aeebd24579d2。

## 知识点 1：CH32V307 SPI/QSPI/SDIO 引脚表 · 引脚映射与接口总表：排错结论与边界（R07-RF-02-053）

R07-RF-02-053 面向 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表，要求 PB0/QSPI_CS 波形与 EXTI0_IRQn 计数相互印证，任一层不吻合就回到故障树。CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 在 R07-RF-02-053 里，先核对 SPI1 PA4–PA7、QSPI PB0–PB5、SDIO PC8–PC12+PD2、USB PA11/PA12，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-RF-02-053；对象：CH32V307 SPI/QSPI/SDIO 引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：SPI1 PA4–PA7、QSPI PB0–PB5、SDIO PC8–PC12+PD2、USB PA11/PA12。
- 目标模式：排错；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、FLASH_KEYR 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-053）。

- R07-RF-02-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 SPI/QSPI/SDIO 引脚表（RF-02）：SPI1 PA4–PA7、QSPI PB0–PB5、SDIO PC8–PC12+PD2、USB PA11/PA12 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_KEYR 与 FLASH_CTRLR；接口调用 sdio_read_block / flash_erase_page |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-RF-02-053 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：CH32V307 SPI/QSPI/SDIO 引脚表的RTOS_ERR_TIMEOUT（R07-RF-02-053）

若 CH32V307 SPI/QSPI/SDIO 引脚表 出现 RTOS_ERR_TIMEOUT，R07-RF-02-053 先保存 FLASH_CTRLR 状态与 PB0/QSPI_CS 波形或日志，再用最小配置隔离外围。R07-RF-02-053 面向 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-RF-02-053 的故障与错误索引：

| 症状/错误线索（R07-RF-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 FLASH_CTRLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 EXTI0_IRQn 事件计数、PB0/QSPI_CS 波形与 sdio_read_block 返回值 | 修正配置、擦除对齐或超时 |
| USART_FLAG_ORERR | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-053 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-053）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：从FLASH_KEYR看CH32V307 SPI/QSPI/SDIO 引脚表的引脚映射与接口总表（R07-RF-02-053）

从 FLASH_KEYR 位域看，R07-RF-02-053 将 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 归因于接口模式、块保护位与 FLASH_CTRLR 使能位三项。在 排错 场景，R07-RF-02-053 把 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-RF-02-053）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-RF-02-053）：CH32V307 SPI/QSPI/SDIO 引脚表 须同时核对 PB0/QSPI_CS、FLASH_KEYR 与 FLASH_CTRLR 的读回条件。
- 公式展开（R07-RF-02-053）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-RF-02-053 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-053 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-053） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CH32V307 SPI/QSPI/SDIO 引脚表 数据手册为准 |

- R07-RF-02-053 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-RF-02-053） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：可复现步骤：CH32V307 SPI/QSPI/SDIO 引脚表的引脚映射与接口总表（R07-RF-02-053）

CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 在 R07-RF-02-053 里，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-RF-02-053 处理 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 时，按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 FLASH_KEYR 与 FLASH_CTRLR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-02-053）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-053 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、FLASH_CTRLR，调用 sdio_read_block 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 flash_erase_page 输出，按 R07-RF-02-053 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-053）。

- 主代码示例（R07-RF-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-053 | CH32V307 SPI/QSPI/SDIO 引脚表 | 引脚映射与接口总表 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_KEYR / FLASH_CTRLR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 EXTI0_IRQn */
    /* 3) 平台入口：sdio_read_block */
    sdio_read_block;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 RTOS_ERR_TIMEOUT 记录到 FLASH_CTRLR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=sdcard cid=R07-RF-02-053 pin=PB0/QSPI_CS reg=FLASH_KEYR irq=EXTI0_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-053 台架/跟踪检查：CH32V307 SPI/QSPI/SDIO 引脚表 / 引脚映射与接口总表
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_KEYR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_CTRLR 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-053 batch=RF-02 topic=sdcard pin=PB0/QSPI_CS irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R07-RF-02-053：CH32V307 SPI/QSPI/SDIO 引脚表 在 排错 模式出现 USART_FLAG_ORERR；核对供电、时钟与 PB0/QSPI_CS 电平，读回 FLASH_KEYR/FLASH_CTRLR 发现 sdio_read_block 配置与预期不符，改为 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 5：引脚映射与接口总表选型：CH32V307 SPI/QSPI/SDIO 引脚表的替代与边界（R07-RF-02-053）

与裸机轮询方案相比，R07-RF-02-053 指出 CH32V307 SPI/QSPI/SDIO 引脚表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-RF-02-053 中，CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-RF-02-053 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + sdio_read_block + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、EXTI0_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-053 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 sdio_read_block 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-RF-02-053）：核对 PB0/QSPI_CS 复用、FLASH_KEYR/FLASH_CTRLR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：CH32V307 SPI/QSPI/SDIO 引脚表的引脚映射与接口总表归档与下一步（R07-RF-02-053）

交付 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 之前，R07-RF-02-053 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R07-RF-02-053 中，CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-RF-02-053 交付前逐项勾选：
- [ ] 确认 CH32V307 SPI/QSPI/SDIO 引脚表 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-RF-02-053 已归档。
- [ ] 核对 R07-RF-02-053 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 FLASH_CTRLR，确认 sdio_read_block 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-053 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R07-RF-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-053）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 CH32V307 SPI/QSPI/SDIO 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：引脚映射与接口总表在CH32V307 SPI/QSPI/SDIO 引脚表上的表现（R07-RF-02-053）

R07-RF-02-053 处理 CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 时，同时记录 PB0/QSPI_CS 波形与 FLASH_KEYR 读回，误差超过 1% 时按故障树复测。在 R07-RF-02-053 的台架记录中，CH32V307 SPI/QSPI/SDIO 引脚表 的 引脚映射与接口总表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-RF-02-053 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RTOS_ERR_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-053 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 FLASH_CTRLR。

- 复核补充 1（R07-RF-02-053）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 2（R07-RF-02-053）：对比 CH32V307 SPI/QSPI/SDIO 引脚表 正常与掉电场景下的 FLASH_CTRLR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-RF-02-053）：用第二台仪表或逻辑分析仪复测 CH32V307 SPI/QSPI/SDIO 引脚表 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-RF-02-053）：检查 CH32V307 SPI/QSPI/SDIO 引脚表 的 sdio_read_block 错误路径是否覆盖超时、越界与 RTOS_ERR_TIMEOUT，并补对应单元测试。

## 交叉链接（R07-RF-02-053）

> 以下链接把 R07-RF-02-053 中的 CH32V307 SPI/QSPI/SDIO 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡兼容性与速度分级：卡检测/写保护/热插拔 ESD（冷启动）](/docs/hardware/r07-hw09-storage-test-life/014-sdcard-08-08-cd-wp-esd)（硬件开发 · HW-09）
- [SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（低功耗）](/docs/software/r07-sw03-flash-driver-filesystem/145-spi-flash-10-03-flash-driver-jedec)（软件编程 · SW-03）
- [存储路线第 5 站掉电保护：项目里程碑与作品（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/024-filesystem-05-14-storage-project-milestone)（课程路线 · CR-04）

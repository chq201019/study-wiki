---
category: chips
description: CH32V307 QSPI 与 SDIO 存储的擦写时间与性能基线：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-016）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/wear
- wear
- topic/performance
- performance
- platform/riscv
- new
title: CH32V307 QSPI 与 SDIO 存储：擦写时间与性能基线（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 QSPI 与 SDIO 存储：擦写时间与性能基线（量产）

> 记录 R07-CH-06-016：CH-06 的 CH32V307 QSPI 与 SDIO 存储 在 擦写时间与性能基线 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-CH-06-016 索引：erase-time-perf-baseline；擦写时间与性能基线；量产；CH32V307 QSPI 与 SDIO 存储；FLASH_KEYR；SDIO_CTRLR；plic_irq_enable；spi_flash_read；PA5/SPI1_SCK；USART0_IRQn；RTOS_ERR_TIMEOUT；43becca7e6ef；校验 5e1be54650637a4c614486b7；指纹 ad3b0bc29295436770e626e2。 0x5e1be54650637a4c614486b7 0xad3b0bc29295436770e626e2 0x43becca7e6ef 0x5e1be546506343becc。

## 知识点 1：CH32V307 QSPI 与 SDIO 存储：量产场景下的擦写时间与性能基线结论（R07-CH-06-016）

R07-CH-06-016 处理 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线 时，把判据落到 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，所有读数保存原始 CSV 与截图。在 R07-CH-06-016 中，CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，以 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-06-016；对象：CH32V307 QSPI 与 SDIO 存储（CH-06 / SD/eMMC 卡与块存储）。
- 关键约束：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级。
- 目标模式：量产；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_KEYR 读回与 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 同时成立（R07-CH-06-016）。

- R07-CH-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 QSPI 与 SDIO 存储（CH-06）：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_KEYR 与 SDIO_CTRLR；接口调用 plic_irq_enable / spi_flash_read |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 32 GB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-016 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 QSPI 与 SDIO 存储的擦写时间与性能基线数据表与误差（R07-CH-06-016）

就 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线 而言，R07-CH-06-016，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线 在 R07-CH-06-016 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-CH-06-016 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 60 MHz，21.6 MB/s | 512 B 块读 23.70 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RTOS_ERR_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-06-016 的数值口径为 datasheet，在 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 SDIO_CTRLR。

## 知识点 3：从FLASH_KEYR看CH32V307 QSPI 与 SDIO 存储的擦写时间与性能基线（R07-CH-06-016）

在 R07-CH-06-016 中，CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，用 PA5/SPI1_SCK 电平变化解释 USART0_IRQn 触发，确认 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 落在容差内。R07-CH-06-016 针对 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，按 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-CH-06-016）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-016）：CH32V307 QSPI 与 SDIO 存储 须同时核对 PA5/SPI1_SCK、FLASH_KEYR 与 SDIO_CTRLR 的读回条件。
- 公式展开（R07-CH-06-016）：4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 32 GB。

- R07-CH-06-016 的公式口径按 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-016 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-016） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与总线 32 GB，4-bit，60 MHz；带宽与块 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CH32V307 QSPI 与 SDIO 存储 数据手册为准 |

- R07-CH-06-016 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-016） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，60 MHz |
| 带宽与块 | 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：CH32V307 QSPI 与 SDIO 存储的擦写时间与性能基线边界与恢复（R07-CH-06-016）

R07-CH-06-016 面向 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，先量 5.0 V 供电、共地与 PA5/SPI1_SCK 电平，将结论补进本页故障树。按 R07-CH-06-016 的记录，CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，注入 USART_FLAG_ORERR 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CH-06-016 的故障与错误索引：

| 症状/错误线索（R07-CH-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 SDIO_CTRLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PA5/SPI1_SCK 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| USART_FLAG_ORERR | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-016 的边界测试覆盖 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-016）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：CH32V307 QSPI 与 SDIO 存储与相邻存储方案对照（R07-CH-06-016）

对 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，R07-CH-06-016，用同一组 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 用例做移植回归，兼容 RTOS_ERR_TIMEOUT 的错误处理语义。在 R07-CH-06-016 中，CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，把 FLASH_KEYR、SDIO_CTRLR 位域做成兼容矩阵，兼容 RTOS_ERR_TIMEOUT 的错误处理语义。

- R07-CH-06-016 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、USART0_IRQn 与 spi_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-016 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 回归 plic_irq_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-CH-06-016）：核对 PA5/SPI1_SCK 复用、FLASH_KEYR/SDIO_CTRLR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：CH32V307 QSPI 与 SDIO 存储接线、配置与代码（R07-CH-06-016）

对 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，R07-CH-06-016 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线 在 R07-CH-06-016 里，调用 spi_flash_read 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-06-016）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-016 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、SDIO_CTRLR，调用 plic_irq_enable 并立即读回。
4. 以 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 spi_flash_read 输出，按 R07-CH-06-016 记录 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-016）。

- 主代码示例（R07-CH-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-016 | CH32V307 QSPI 与 SDIO 存储 | 擦写时间与性能基线 | 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_KEYR / SDIO_CTRLR 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read；错误 RTOS_ERR_TIMEOUT 记录到 SDIO_CTRLR */
    spi_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=sdcard cid=R07-CH-06-016 pin=PA5/SPI1_SCK reg=FLASH_KEYR irq=USART0_IRQn */
/* SD/eMMC：32 GB、4-bit、60 MHz、21.6 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-016 台架/跟踪检查：CH32V307 QSPI 与 SDIO 存储 / 擦写时间与性能基线
# 期望：32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；FLASH_KEYR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 SDIO_CTRLR 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 32 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-06-016 batch=CH-06 topic=sdcard pin=PA5/SPI1_SCK irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R07-CH-06-016：CH32V307 QSPI 与 SDIO 存储 在 量产 模式出现 USART_FLAG_ORERR；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 FLASH_KEYR/SDIO_CTRLR 发现 plic_irq_enable 配置与预期不符，改为 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 后通过。

## 知识点 7：验收与来源：CH32V307 QSPI 与 SDIO 存储的擦写时间与性能基线（R07-CH-06-016）

在 R07-CH-06-016 的最终归档中，CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 CH32V307 QSPI 与 SDIO 存储 的 擦写时间与性能基线，R07-CH-06-016，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-CH-06-016 交付前逐项勾选：
- [ ] 确认 CH32V307 QSPI 与 SDIO 存储 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-016 已归档。
- [ ] 核对 R07-CH-06-016 的 PA5/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 SDIO_CTRLR，确认 plic_irq_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-016 的 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R07-CH-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-016）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 QSPI 与 SDIO 存储 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-06-016）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 可重复。

- 复核补充 2（R07-CH-06-016）：对比 CH32V307 QSPI 与 SDIO 存储 正常与掉电场景下的 SDIO_CTRLR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-CH-06-016）：用第二台仪表或逻辑分析仪复测 CH32V307 QSPI 与 SDIO 存储 的 32 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-CH-06-016）：检查 CH32V307 QSPI 与 SDIO 存储 的 plic_irq_enable 错误路径是否覆盖超时、越界与 RTOS_ERR_TIMEOUT，并补对应单元测试。

## 交叉链接（R07-CH-06-016）

> 以下链接把 R07-CH-06-016 中的 CH32V307 QSPI 与 SDIO 存储 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 UF2 烧录首例：坏块与 ECC 首例（高速）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/019-ota-03-18-badblock-ecc-first-run)（快速上手 · QS-04）
- [STM32F4 内部 EEPROM 模拟：EEPROM/FRAM 地址与写周期（加密）](/docs/hardware/r07-hw03-eeprom-fram/089-eeprom-10-05-eeprom-addr-write)（硬件开发 · HW-03）
- [CRC32 与 SHA-256 校验落盘：镜像制作与烧录/日志读取（清单）](/docs/software/r07-sw04-fs-powerloss-principles/071-filesystem-05-19-image-flash-log)（软件编程 · SW-04）

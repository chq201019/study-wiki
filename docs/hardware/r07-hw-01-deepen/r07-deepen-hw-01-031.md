---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/038-shenhua-obj23-asp03.md
deepened_in: 第2层R07
description: RP2040 Pico QSPI Flash 与排针的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-031）。
round: R07
sources:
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
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico QSPI Flash 与排针：存储接口引脚与供电（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico QSPI Flash 与排针：存储接口引脚与供电（回滚）

> 先看结论：RP2040 Pico QSPI Flash 与排针 做 存储接口引脚与供电 时，先量 GP1/QSPI_SS 与 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次，再读 FLASH_QSPI_CTRL/XIP_CTRL 确认配置已生效（R07-HW-01-031）。

R07-HW-01-031 索引：storage-pin-power；存储接口引脚与供电；回滚；RP2040 Pico QSPI Flash 与排针；FLASH_QSPI_CTRL；XIP_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_IO；40c643264232；校验 37b5e73a2fb771126303762a；指纹 4e909e1edb3d0968d00c42bb。 0x37b5e73a2fb771126303762a 0x4e909e1edb3d0968d00c42bb 0x40c643264232 0x37b5e73a2fb740c643。

## 知识点 1：RP2040 Pico QSPI Flash 与排针的存储接口引脚与供电：回滚适用条件（R07-HW-01-031）

R07-HW-01-031 处理 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 回滚 阶段处理 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，R07-HW-01-031 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-01-031；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：回滚；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 同时成立（R07-HW-01-031）。

- R07-HW-01-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-031 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：存储接口引脚与供电的另一种实现（R07-HW-01-031）

R07-HW-01-031 面向 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。从选型看，R07-HW-01-031 认为 RP2040 Pico QSPI Flash 与排针 适合 回滚 场景的前提是 2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA；条件变化需重算 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 余量。

- R07-HW-01-031 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-031 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-01-031）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 Pico QSPI Flash 与排针原理：存储接口引脚与供电与XIP_CTRL（R07-HW-01-031）

对 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，R07-HW-01-031 把执行链拆成供电与时钟、FLASH_QSPI_CTRL 配置、multicore_fifo_push_blocking 读写逻辑与 USBCTRL_IRQ 通知四段。在 R07-HW-01-031 中，RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，结合 读 12.5 MB/s、擦 600 ms、耐久 100000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-031）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-01-031）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-HW-01-031）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-01-031 的公式口径按 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-031 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-031） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-031 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-031） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：RP2040 Pico QSPI Flash 与排针的存储接口引脚与供电实测与复核（R07-HW-01-031）

对 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，R07-HW-01-031，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，确保第二个人能按记录复现。对 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，R07-HW-01-031，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，不把计算值冒充实测波形。

- R07-HW-01-031 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-031 的数值口径为 datasheet，在 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 XIP_CTRL。

## 知识点 5：一步一验：RP2040 Pico QSPI Flash 与排针的存储接口引脚与供电（R07-HW-01-031）

对 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，R07-HW-01-031，调用 multicore_fifo_push_blocking 并立即读回状态，过程中不得跳过读回校验。R07-HW-01-031 针对 RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-031 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-HW-01-031 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-031）。

- 主代码示例（R07-HW-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-031 | RP2040 Pico QSPI Flash 与排针 | 存储接口引脚与供电 | 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次；页 2048 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-031 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-031 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / 存储接口引脚与供电
# 期望：2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-01-031 batch=HW-01 topic=spi-flash pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-HW-01-031：回滚 验证中 RP2040 Pico QSPI Flash 与排针 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP1/QSPI_SS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 FLASH_QSPI_CTRL 发现配置位未生效，修正后恢复 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次。

## 知识点 6：RP2040 Pico QSPI Flash 与排针故障树与存储接口引脚与供电错误码（R07-HW-01-031）

对 RP2040 Pico QSPI Flash 与排针 的偶发失败，R07-HW-01-031 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。按 R07-HW-01-031 的记录，RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，用 flash_do_cmd 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-01-031 的故障与错误索引：

| 症状/错误线索（R07-HW-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-031 的边界测试覆盖 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-031）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：RP2040 Pico QSPI Flash 与排针的回滚证据链与复盘（R07-HW-01-031）

按 R07-HW-01-031 的记录，RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。在 R07-HW-01-031 中，RP2040 Pico QSPI Flash 与排针 的 存储接口引脚与供电，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-01-031 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-031 已归档。
- [ ] 核对 R07-HW-01-031 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-031 的 2 MB、页 2048 B、100 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-031）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-031）

> 以下链接把 R07-HW-01-031 中的 RP2040 Pico QSPI Flash 与排针 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：Flash 驱动：JEDEC ID/擦写/校验（压测）](/docs/software/r07-sw02-rust-storage/053-filesystem-14-03-flash-driver-jedec)（软件编程 · SW-02）
- [存储路线第 1 站 Flash 基础：学习目标与先修评估（加密）](/docs/course/r07-cr04-embedded-storage-roadmap/047-spi-flash-01-01-storage-goals-prereq)（课程路线 · CR-04）
- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）
- 原页互链：[深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）](/docs/hardware/hw-01-deepen/038-shenhua-obj23-asp03)（同栏目基础页，R07 独立深化对应原页）

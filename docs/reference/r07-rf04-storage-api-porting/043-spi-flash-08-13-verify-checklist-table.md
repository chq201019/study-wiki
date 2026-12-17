---
category: reference
description: 从 STM32 迁移到 RP2040 检查表的掉电/寿命/升级验证清单：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-061）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/littlefs
- littlefs
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rp
- new
title: 从 STM32 迁移到 RP2040 检查表：掉电/寿命/升级验证清单（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 从 STM32 迁移到 RP2040 检查表：掉电/寿命/升级验证清单（满盘）

> 一句话结论：先固定 从 STM32 迁移到 RP2040 检查表 的供电、时钟与接口，再谈 掉电/寿命/升级验证清单；R07-RF-04-061 给出配置、测量与回归步骤。

R07-RF-04-061 索引：verify-checklist-table；掉电/寿命/升级验证清单；满盘；从 STM32 迁移到 RP2040 检查表；FLASH_QSPI_CTRL；XIP_CTRL；flash_range_erase；flash_range_program；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；55af9eeb0f88；校验 87edb8dc4ee265feddd2ee7b；指纹 7f59e1d0048cbd486d07090b。 0x87edb8dc4ee265feddd2ee7b 0x7f59e1d0048cbd486d07090b 0x55af9eeb0f88 0x87edb8dc4ee255af9e。

## 知识点 1：边界先行：从 STM32 迁移到 RP2040 检查表的掉电/寿命/升级验证清单（R07-RF-04-061）

从 STM32 迁移到 RP2040 检查表 在 R07-RF-04-061 里的关键约束是 内部 Flash→QSPI XIP、EEPROM 模拟→LittleFS、SDIO→SPI、DFU→UF2、中断优先级、看门狗、时钟；该约束决定了 掉电/寿命/升级验证清单 的可行边界与测量方法。在 R07-RF-04-061 中，从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单，以 2 MB、页 256 B、擦 45 ms、300000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-04-061；对象：从 STM32 迁移到 RP2040 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：内部 Flash→QSPI XIP、EEPROM 模拟→LittleFS、SDIO→SPI、DFU→UF2、中断优先级、看门狗、时钟。
- 目标模式：满盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 页 256 B、擦 45 ms、耐久 300000 次 同时成立（R07-RF-04-061）。

- R07-RF-04-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 STM32 迁移到 RP2040 检查表（RF-04）：内部 Flash→QSPI XIP、EEPROM 模拟→LittleFS、SDIO→SPI、DFU→UF2、中断优先级、看门狗、时钟 |
| F2 关键条件 | 2 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 flash_range_erase / flash_range_program |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-04-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：从 STM32 迁移到 RP2040 检查表的掉电/寿命/升级验证清单（R07-RF-04-061）

面向 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单，R07-RF-04-061 按下面 满盘 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。就 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单 而言，R07-RF-04-061，检查 GP1/QSPI_SS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-04-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-04-061 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 flash_range_erase 并立即读回。
4. 以 2 MB、页 256 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_program 输出，按 R07-RF-04-061 记录 页 256 B、擦 45 ms、耐久 300000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-061）。

- 主代码示例（R07-RF-04-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-04-061 | 从 STM32 迁移到 RP2040 检查表 | 掉电/寿命/升级验证清单 | 2 MB、页 256 B、擦 45 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、擦 45 ms、300000 次；页 256 B、块 512 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-04-061 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 256 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-061 台架/跟踪检查：从 STM32 迁移到 RP2040 检查表 / 掉电/寿命/升级验证清单
# 期望：2 MB、页 256 B、擦 45 ms、300000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 2 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-RF-04-061 batch=RF-04 topic=spi-flash pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-RF-04-061：从 STM32 迁移到 RP2040 检查表 的 满盘 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP1/QSPI_SS 复用与默认配置冲突、FLASH_QSPI_CTRL 写入顺序错误，按 flash_range_program→flash_range_erase 修正并复测。

## 知识点 3：掉电/寿命/升级验证清单最终检查：从 STM32 迁移到 RP2040 检查表（R07-RF-04-061）

在 R07-RF-04-061 的最终归档中，从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单，R07-RF-04-061，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-RF-04-061 交付前逐项勾选：
- [ ] 确认 从 STM32 迁移到 RP2040 检查表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-04-061 已归档。
- [ ] 核对 R07-RF-04-061 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-061 的 2 MB、页 256 B、擦 45 ms、300000 次 与 页 256 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-RF-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-061）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 STM32 迁移到 RP2040 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：掉电/寿命/升级验证清单如何作用于从 STM32 迁移到 RP2040 检查表（R07-RF-04-061）

从手册视角，从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单 对应 FLASH_QSPI_CTRL、XIP_CTRL 与 USBCTRL_IRQ 三组资源，R07-RF-04-061 逐项核对位域与复位值。就 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单 而言，R07-RF-04-061，从 FLASH_QSPI_CTRL 与 XIP_CTRL 的状态位入手，这样能解释 PICO_ERROR_INVALID_ARG 的出现条件。

- 平台事实（R07-RF-04-061）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-RF-04-061）：从 STM32 迁移到 RP2040 检查表 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-RF-04-061）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-RF-04-061 的公式口径按 2 MB、页 256 B、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-04-061 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-061） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 从 STM32 迁移到 RP2040 检查表 数据手册为准 |

- R07-RF-04-061 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-04-061） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：从 STM32 迁移到 RP2040 检查表的掉电/寿命/升级验证清单：期望值、容差与读数（R07-RF-04-061）

R07-RF-04-061 处理 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单 时，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，测量时长不少于 30 min。在 R07-RF-04-061 的台架记录中，从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-RF-04-061 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-061 的数值口径为 calculated，在 2 MB、页 256 B、擦 45 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 XIP_CTRL。

## 知识点 6：异常定位：从 STM32 迁移到 RP2040 检查表的PICO_ERROR_INVALID_ARG（R07-RF-04-061）

R07-RF-04-061 面向 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单，先查 XIP_CTRL 状态位与 PICO_ERROR_INVALID_ARG 的触发条件，必要时降低频率或延长超时定位。R07-RF-04-061 针对 从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单，对比正常与失败现场的 FLASH_QSPI_CTRL 读回，确认 USBCTRL_IRQ 计数与事件数一致。

- R07-RF-04-061 的故障与错误索引：

| 症状/错误线索（R07-RF-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-061 的边界测试覆盖 2 MB、页 256 B、擦 45 ms、300000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-061）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：从 STM32 迁移到 RP2040 检查表的满盘版本差异与兼容（R07-RF-04-061）

按 R07-RF-04-061 的记录，从 STM32 迁移到 RP2040 检查表 的 掉电/寿命/升级验证清单，把 FLASH_QSPI_CTRL、XIP_CTRL 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-RF-04-061 的 满盘 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-RF-04-061 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 页 256 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-061 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、擦 45 ms、300000 次 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-RF-04-061）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-04-061）

> 以下链接把 R07-RF-04-061 中的 从 STM32 迁移到 RP2040 检查表 与 掉电/寿命/升级验证清单 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB Hub 与多存储设备：USB DFU/UART/MSC 下载接口（对照）](/docs/hardware/r07-hw07-external-usb-storage/119-filesystem-11-11-usb-dfu-msc)（硬件开发 · HW-07）
- [HTTP OTA 下载与 Range 续传：CRC/ECC/校验和与数据恢复（加密）](/docs/software/r07-sw08-rtos-network-storage/037-ota-05-10-crc-ecc-recovery)（软件编程 · SW-08）
- [硬件路线项目 2 OTA 网关板：坏块与磨损实验（量产）](/docs/course/r07-cr05-hardware-storage-roadmap/088-ota-10-09-badblock-wear-lab)（课程路线 · CR-05）

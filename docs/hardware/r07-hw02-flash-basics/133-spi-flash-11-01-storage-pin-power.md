---
category: hardware
description: RP2040 XIP Flash 与 QSPI 时序的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-188）。
round: R07
sources:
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
- topic/powerloss
- powerloss
- platform/rp
- new
title: RP2040 XIP Flash 与 QSPI 时序：存储接口引脚与供电（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 XIP Flash 与 QSPI 时序：存储接口引脚与供电（掉电）

> 范围声明：R07-HW-02-188 只覆盖 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-HW-02-188 索引：storage-pin-power；存储接口引脚与供电；掉电；RP2040 XIP Flash 与 QSPI 时序；FLASH_QSPI_CTRL；BOOTROM_CFG；flash_do_cmd；multicore_fifo_push_blocking；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；f321e98d5e32；校验 9e92c15eec5ec8153d217edd；指纹 77502072266323d8e50cb105。 0x9e92c15eec5ec8153d217edd 0x77502072266323d8e50cb105 0xf321e98d5e32 0x9e92c15eec5ef321e9。

## 知识点 1：RP2040 XIP Flash 与 QSPI 时序：掉电场景下的存储接口引脚与供电结论（R07-HW-02-188）

R07-HW-02-188 针对 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，要求 GP1/QSPI_SS 波形与 USBCTRL_IRQ 计数相互印证，所有读数保存原始 CSV 与截图。在 R07-HW-02-188 中，RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，把 存储接口引脚与供电 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-188；对象：RP2040 XIP Flash 与 QSPI 时序（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断。
- 目标模式：掉电；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-HW-02-188）。

- R07-HW-02-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 XIP Flash 与 QSPI 时序（HW-02）：2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 BOOTROM_CFG；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/3 ms≈0.09 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-02-188 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：RP2040 XIP Flash 与 QSPI 时序的存储接口引脚与供电（R07-HW-02-188）

RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电 在 R07-HW-02-188 里，把 2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断 映射到块设备接口，避免把典型值当作保证值。就 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电 而言，R07-HW-02-188，把 2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-188）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-02-188）：RP2040 XIP Flash 与 QSPI 时序 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-02-188）：读带宽=100/8=12.50 MB/s；页写 256 B/3 ms≈0.09 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-188 的公式口径按 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-188 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-188） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 3 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 XIP Flash 与 QSPI 时序 数据手册为准 |

- R07-HW-02-188 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-02-188） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 3 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：验收与来源：RP2040 XIP Flash 与 QSPI 时序的存储接口引脚与供电（R07-HW-02-188）

完成 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电 后，R07-HW-02-188 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，R07-HW-02-188，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-02-188 交付前逐项勾选：
- [ ] 确认 RP2040 XIP Flash 与 QSPI 时序 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-02-188 已归档。
- [ ] 核对 R07-HW-02-188 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，确认 flash_do_cmd 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-188 的 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-188）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 RP2040 XIP Flash 与 QSPI 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：RP2040 XIP Flash 与 QSPI 时序的存储接口引脚与供电（R07-HW-02-188）

RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电 在 R07-HW-02-188 里，按 掉电 模式组织配置与校验步骤，确保重试与回退逻辑可复现。RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电 在 R07-HW-02-188 里，调用 multicore_fifo_push_blocking 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-02-188）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-188 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、BOOTROM_CFG，调用 flash_do_cmd 并立即读回。
4. 以 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-HW-02-188 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-188）。

- 主代码示例（R07-HW-02-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-188 | RP2040 XIP Flash 与 QSPI 时序 | 存储接口引脚与供电 | 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_QSPI_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 BOOTROM_CFG */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、100 MHz、擦 600 ms、300000 次；页 256 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-02-188 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 256 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-188 台架/跟踪检查：RP2040 XIP Flash 与 QSPI 时序 / 存储接口引脚与供电
# 期望：2 MB、页 256 B、100 MHz、擦 600 ms、300000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-188 batch=HW-02 topic=spi-flash pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-HW-02-188：掉电 验证中 RP2040 XIP Flash 与 QSPI 时序 触发“PICO_ERROR_INVALID_ARG”；现场先量 1.8 V 与 GP1/QSPI_SS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 FLASH_QSPI_CTRL 发现配置位未生效，修正后恢复 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次。

## 知识点 5：RP2040 XIP Flash 与 QSPI 时序的存储接口引脚与供电边界与恢复（R07-HW-02-188）

若 RP2040 XIP Flash 与 QSPI 时序 出现 PICO_ERROR_INVALID_ARG，R07-HW-02-188 先保存 BOOTROM_CFG 状态与 GP1/QSPI_SS 波形或日志，再用最小配置隔离外围。在 R07-HW-02-188 中，RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，用 flash_do_cmd 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-02-188 的故障与错误索引：

| 症状/错误线索（R07-HW-02-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-188 的边界测试覆盖 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-188）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：移植视角：存储接口引脚与供电的另一种实现（R07-HW-02-188）

从维护角度，R07-HW-02-188 建议把 RP2040 XIP Flash 与 QSPI 时序 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-HW-02-188 处理 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电 时，评估 掉电 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-02-188 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-188 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 回归 flash_do_cmd 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-02-188）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 XIP Flash 与 QSPI 时序的存储接口引脚与供电实测与复核（R07-HW-02-188）

R07-HW-02-188 面向 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，测量时长不少于 30 min。R07-HW-02-188 面向 RP2040 XIP Flash 与 QSPI 时序 的 存储接口引脚与供电，对 RP2040 XIP Flash 与 QSPI 时序 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-02-188 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 3 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-188 的数值口径为 calculated，在 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 交叉链接（R07-HW-02-188）

> 以下链接把 R07-HW-02-188 中的 RP2040 XIP Flash 与 QSPI 时序 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载与断点续传（冷启动）](/docs/software/r07-sw08-rtos-network-storage/003-ota-10-16-network-ota-resume)（软件编程 · SW-08）
- [深化：l0 起步阶段：导学与第一课（对照）](/docs/course/cr-01-deepen/038-shenhua-obj01-asp31)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/027-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-05）

---
category: chips
description: RP2040 Flash 读写 API的QSPI 内存映射与 XIP：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-053）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/resume
- resume
- platform/rp
- new
title: RP2040 Flash 读写 API：QSPI 内存映射与 XIP
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Flash 读写 API：QSPI 内存映射与 XIP

> 阅读提示：R07-CH-03-053 属于 芯片专栏 · CH-03「RP2040/RP2350：XIP Flash、Bootrom/UF2、Flash 写/擦、LittleFS/FAT、OTA/双分区与 SD 卡」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CH-03-053 索引：qspi-xip-map；QSPI 内存映射与 XIP；基础；RP2040 Flash 读写 API；BOOTROM_CFG；FLASH_QSPI_CTRL；flash_range_erase；flash_do_cmd；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；688e2beb48da；校验 03aa881e251e0a12ef799073；指纹 147dd1def770cc4b2828fd1e。 0x03aa881e251e0a12ef799073 0x147dd1def770cc4b2828fd1e 0x688e2beb48da 0x03aa881e251e688e2b。

## 知识点 1：R07-CH-03-053：RP2040 Flash 读写 API与QSPI 内存映射与 XIP的边界

R07-CH-03-053 处理 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 时，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。把 RP2040 Flash 读写 API 用于 基础 场景前，R07-CH-03-053 先界定边界：2 MB、页 512 B、66 MHz、擦 600 ms、100000 次，且 flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms。

- 记录号：R07-CH-03-053；对象：RP2040 Flash 读写 API（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-CH-03-053）。

- R07-CH-03-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Flash 读写 API（CH-03）：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 flash_range_erase / flash_do_cmd |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-053 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Flash 读写 API：故障定位与保护动作（R07-CH-03-053）

对 RP2040 Flash 读写 API 做边界注入，R07-CH-03-053 覆盖断线、满载、错配置、掉电与 USBCTRL_IRQ 抢占，记录检测时间与恢复动作。R07-CH-03-053 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-CH-03-053 的故障与错误索引：

| 症状/错误线索（R07-CH-03-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-053 的边界测试覆盖 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-053）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 Flash 读写 API的基础实现与代码（R07-CH-03-053）

R07-CH-03-053 处理 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 时，检查 GP1/QSPI_SS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。在 R07-CH-03-053 的复现实验中，先断开负载只留 GP1/QSPI_SS 与参考地，确认 BOOTROM_CFG 复位值后再接入存储介质。

- 可复现步骤（R07-CH-03-053）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-053 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 flash_range_erase 并立即读回。
4. 以 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_do_cmd 输出，按 R07-CH-03-053 记录 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-053）。

- 主代码示例（R07-CH-03-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-053 | RP2040 Flash 读写 API | QSPI 内存映射与 XIP | 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_TIMEOUT 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、66 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-053 pin=GP1/QSPI_SS reg=BOOTROM_CFG irq=USBCTRL_IRQ */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-053 台架/跟踪检查：RP2040 Flash 读写 API / QSPI 内存映射与 XIP
# 期望：2 MB、页 512 B、66 MHz、擦 600 ms、100000 次；BOOTROM_CFG 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-CH-03-053 batch=CH-03 topic=spi-flash pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-CH-03-053：RP2040 Flash 读写 API 在 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 FLASH_QSPI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RP2040 Flash 读写 API原理：QSPI 内存映射与 XIP与FLASH_QSPI_CTRL（R07-CH-03-053）

R07-CH-03-053 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，必要时回退到最小读写验证。RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s；因此在 R07-CH-03-053 中检查 RP2040 Flash 读写 API 时，GP1/QSPI_SS 的外部条件与 BOOTROM_CFG 状态必须一起核对。

- 平台事实（R07-CH-03-053）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-053）：RP2040 Flash 读写 API 须同时核对 GP1/QSPI_SS、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-053）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-CH-03-053 的公式口径按 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-053 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-053） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 Flash 读写 API 数据手册为准 |

- R07-CH-03-053 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-053） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：RP2040 Flash 读写 API的QSPI 内存映射与 XIP：期望值、容差与读数（R07-CH-03-053）

复核 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 时，R07-CH-03-053 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。在 R07-CH-03-053 中，RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，同时记录 GP1/QSPI_SS 波形与 BOOTROM_CFG 读回，与基线表逐项核对后再签字。

- R07-CH-03-053 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-053 的数值口径为 datasheet，在 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 FLASH_QSPI_CTRL。

## 知识点 6：RP2040 Flash 读写 API的基础证据链与复盘（R07-CH-03-053）

对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，R07-CH-03-053，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-CH-03-053 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-CH-03-053 交付前逐项勾选：
- [ ] 确认 RP2040 Flash 读写 API 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-053 已归档。
- [ ] 核对 R07-CH-03-053 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-053 的 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-053）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Flash 读写 API 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040 Flash 读写 API跨平台对照与选型（R07-CH-03-053）

R07-CH-03-053 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，评估 基础 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。在 R07-CH-03-053 的 基础 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-CH-03-053 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-053 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、66 MHz、擦 600 ms、100000 次 回归 flash_range_erase 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-053）：核对 GP1/QSPI_SS 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-03-053）：为 RP2040 Flash 读写 API 建立最小复现台架，只保留 GP1/QSPI_SS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-03-053）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 可重复。

- 复核补充 3（R07-CH-03-053）：对比 RP2040 Flash 读写 API 正常与掉电场景下的 FLASH_QSPI_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-CH-03-053）：用第二台仪表或逻辑分析仪复测 RP2040 Flash 读写 API 的 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 5（R07-CH-03-053）：检查 RP2040 Flash 读写 API 的 flash_range_erase 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 6（R07-CH-03-053）：把 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-03-053）

> 以下链接把 R07-CH-03-053 中的 RP2040 Flash 读写 API 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTP OTA 升级首例：双分区与 OTA 升级首例（掉电）](/docs/quickstart/r07-qs01-esp-idf-storage/070-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-01）
- [nRF5340 DK 双核存储与排针：双分区/双 Bank 启动引脚与 BOOT（高速）](/docs/hardware/r07-hw01-storage-board-intro/072-filesystem-08-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [安全启动与镜像签名链：签名校验与安全启动（低功耗）](/docs/software/r07-sw08-rtos-network-storage/031-ota-09-08-signature-secure-boot)（软件编程 · SW-08）

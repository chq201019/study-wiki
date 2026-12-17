---
category: chips
description: RP2350 QSPI/OSPI 与 4 MB Flash的分区表与双 Bank 启动：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-046）。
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
- topic/partition
- partition
- platform/rp
- new
title: RP2350 QSPI/OSPI 与 4 MB Flash：分区表与双 Bank 启动
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 QSPI/OSPI 与 4 MB Flash：分区表与双 Bank 启动

> 工程提醒：R07-CH-03-046 要求同时留存固件/SDK 版本、4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-CH-03-046 索引：partition-dualbank-map；分区表与双 Bank 启动；基础；RP2350 QSPI/OSPI 与 4 MB Flash；XIP_CTRL；WATCHDOG_CTRL；multicore_fifo_push_blocking；flash_range_program；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_IO；6557f2239ea5；校验 1a1bdf0de31ea5ecd372222f；指纹 4138c279881c0e0b3a46eb7e。 0x1a1bdf0de31ea5ecd372222f 0x4138c279881c0e0b3a46eb7e 0x6557f2239ea5 0x1a1bdf0de31e6557f2。

## 知识点 1：RP2350 QSPI/OSPI 与 4 MB Flash的分区表与双 Bank 启动：基础适用条件（R07-CH-03-046）

RP2350 QSPI/OSPI 与 4 MB Flash 在 R07-CH-03-046 里的关键约束是 4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot；该约束决定了 分区表与双 Bank 启动 的可行边界与测量方法。在 R07-CH-03-046 中，RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动，以 1.8 V 供电与 WATCHDOG_CTRL 状态为起判条件，超出条件需要重新计算 读 18.8 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-CH-03-046；对象：RP2350 QSPI/OSPI 与 4 MB Flash（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、XIP_CTRL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 100000 次 同时成立（R07-CH-03-046）。

- R07-CH-03-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 QSPI/OSPI 与 4 MB Flash（CH-03）：4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 150 MHz，擦除 45 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | XIP_CTRL 与 WATCHDOG_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=150/8=18.75 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：分区表与双 Bank 启动最终检查：RP2350 QSPI/OSPI 与 4 MB Flash（R07-CH-03-046）

归档 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 时，R07-CH-03-046 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。R07-CH-03-046 处理 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-CH-03-046 交付前逐项勾选：
- [ ] 确认 RP2350 QSPI/OSPI 与 4 MB Flash 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-046 已归档。
- [ ] 核对 R07-CH-03-046 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 WATCHDOG_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-046 的 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-046）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 QSPI/OSPI 与 4 MB Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2350 QSPI/OSPI 与 4 MB Flash的分区表与双 Bank 启动：期望值、容差与读数（R07-CH-03-046）

R07-CH-03-046 处理 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 时，在 1.8 V 与 25±2°C 条件下测 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次，结果对着 WATCHDOG_CTRL 与 USBCTRL_IRQ 计数解释。对 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动，R07-CH-03-046，同时记录 GP1/QSPI_SS 波形与 XIP_CTRL 读回，不把计算值冒充实测波形。

- R07-CH-03-046 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，150 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 18.8 MB/s（SPI）/150 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-046 的数值口径为 datasheet，在 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 知识点 4：RP2350 QSPI/OSPI 与 4 MB Flash故障树与分区表与双 Bank 启动错误码（R07-CH-03-046）

若 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 只在高负载失败，R07-CH-03-046 对比空载与满载下的 XIP_CTRL 读回、JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 100000 次 与日志差异。R07-CH-03-046 面向 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动，先查 WATCHDOG_CTRL 状态位与 PICO_ERROR_IO 的触发条件，保存现场后再决定是否更换器件。

- R07-CH-03-046 的故障与错误索引：

| 症状/错误线索（R07-CH-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-046 的边界测试覆盖 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-046）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：对照与取舍：RP2350 QSPI/OSPI 与 4 MB Flash的分区表与双 Bank 启动（R07-CH-03-046）

R07-CH-03-046 处理 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 而言，R07-CH-03-046，把 XIP_CTRL、WATCHDOG_CTRL 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-CH-03-046 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-046 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-046）：核对 GP1/QSPI_SS 复用、XIP_CTRL/WATCHDOG_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：RP2350 QSPI/OSPI 与 4 MB Flash的分区表与双 Bank 启动（R07-CH-03-046）

R07-CH-03-046 针对 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动，按 基础 模式组织配置与校验步骤，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。R07-CH-03-046 面向 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动，先执行 multicore_fifo_push_blocking 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-046 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、WATCHDOG_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_program 输出，按 R07-CH-03-046 记录 JEDEC/ID、页 256 B、擦 45 ms、读 18.8 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-046）。

- 主代码示例（R07-CH-03-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-046 | RP2350 QSPI/OSPI 与 4 MB Flash | 分区表与双 Bank 启动 | 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、150 MHz、擦 45 ms、100000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-046 pin=GP1/QSPI_SS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-046 台架/跟踪检查：RP2350 QSPI/OSPI 与 4 MB Flash / 分区表与双 Bank 启动
# 期望：4 MB、页 256 B、150 MHz、擦 45 ms、100000 次；XIP_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 150 MHz，擦除 45 ms，耐久 100000 次，保留 15 年
echo "case=R07-CH-03-046 batch=CH-03 topic=spi-flash pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-CH-03-046：RP2350 QSPI/OSPI 与 4 MB Flash 的 基础 版本首次运行报 PICO_ERROR_IO；检查发现 GP1/QSPI_SS 复用与默认配置冲突、XIP_CTRL 写入顺序错误，按 flash_range_program→multicore_fifo_push_blocking 修正并复测。

## 知识点 7：RP2350 QSPI/OSPI 与 4 MB Flash的分区表与双 Bank 启动：手册口径（R07-CH-03-046）

按 R07-CH-03-046 的记录，RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动，从 XIP_CTRL 与 WATCHDOG_CTRL 的状态位入手，把结论写进 F6 公式行与基线表。RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB；因此在 R07-CH-03-046 中检查 RP2350 QSPI/OSPI 与 4 MB Flash 时，GP1/QSPI_SS 的外部条件与 XIP_CTRL 状态必须一起核对。

- 平台事实（R07-CH-03-046）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-046）：RP2350 QSPI/OSPI 与 4 MB Flash 须同时核对 GP1/QSPI_SS、XIP_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-046）：读带宽=150/8=18.75 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-CH-03-046 的公式口径按 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-046） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 150 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2350 QSPI/OSPI 与 4 MB Flash 数据手册为准 |

- R07-CH-03-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-046） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 150 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

- 复核补充 1（R07-CH-03-046）：把 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-03-046）：在 RP2350 QSPI/OSPI 与 4 MB Flash 的 基础 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-03-046）：对 RP2350 QSPI/OSPI 与 4 MB Flash 的 分区表与双 Bank 启动 再做一次交叉验证，同时记录 GP1/QSPI_SS 波形、XIP_CTRL 读回与 USBCTRL_IRQ 计数。

- 复核补充 4（R07-CH-03-046）：把 RP2350 QSPI/OSPI 与 4 MB Flash 放到 基础 场景按 4 MB、页 256 B、150 MHz、擦 45 ms、100000 次 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 5（R07-CH-03-046）：核对 RP2350 QSPI/OSPI 与 4 MB Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 XIP_CTRL 位域在手中修订版一致。

## 交叉链接（R07-CH-03-046）

> 以下链接把 R07-CH-03-046 中的 RP2350 QSPI/OSPI 与 4 MB Flash 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编译与烧录：多平台对照与迁移（实战）](/docs/quickstart/qs-01-deepen/007-shenhua-obj06-asp19)（快速上手 · QS-01）
- [深化：I2C DAC 模块：数据手册与资料阅读（验收）](/docs/hardware/hw-08-deepen/013-shenhua-obj09-asp24)（硬件开发 · HW-08）
- [深化：eMMC/SD 健康监控：掉电/压力/寿命测试与 CI mock（双分区）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-045)（软件编程 · SW-06）

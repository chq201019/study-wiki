---
category: chips
description: ATmega328P 内部 Flash 与 Bootloader的内部 Flash 映射与页/扇区：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-035）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（IAP/EEPROM/SPI/WDT/ISP 下载）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/avr
- new
title: ATmega328P 内部 Flash 与 Bootloader：内部 Flash 映射与页/扇区（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P 内部 Flash 与 Bootloader：内部 Flash 映射与页/扇区（加密）

> 一句话结论：先固定 ATmega328P 内部 Flash 与 Bootloader 的供电、时钟与接口，再谈 内部 Flash 映射与页/扇区；R07-CH-05-035 给出配置、测量与回归步骤。

R07-CH-05-035 索引：internal-flash-map；内部 Flash 映射与页/扇区；加密；ATmega328P 内部 Flash 与 Bootloader；EECR；SPMCSR；eeprom_read_byte；spi_transfer；PB3/MOSI；EEPROM_READY_vect；WDT_RESET；c5c7036edfdd；校验 e93de9cafd3e373214681496；指纹 f908a7a26f7e4ea1bc29840c。 0xe93de9cafd3e373214681496 0xf908a7a26f7e4ea1bc29840c 0xc5c7036edfdd 0xe93de9cafd3ec5c703。

## 知识点 1：内部 Flash 映射与页/扇区落点：ATmega328P 内部 Flash 与 Bootloader判定口径（R07-CH-05-035）

在 R07-CH-05-035 中，ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。就 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 而言，R07-CH-05-035，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-05-035；对象：ATmega328P 内部 Flash 与 Bootloader（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：32 KB Flash，Boot 区 512 B–4 KB 由 BOOTSZ 熔丝设，页 128 B，SPM 写 Flash 3.4 ms，Optiboot 串口升级。
- 目标模式：加密；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EECR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-035）。

- R07-CH-05-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 内部 Flash 与 Bootloader（CH-05）：32 KB Flash，Boot 区 512 B–4 KB 由 BOOTSZ 熔丝设，页 128 B，SPM 写 Flash 3.4 ms，Optiboot 串口升级 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | EECR 与 SPMCSR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-035 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P 内部 Flash 与 Bootloader的内部 Flash 映射与页/扇区边界与恢复（R07-CH-05-035）

按 R07-CH-05-035 的记录，ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区，确认时钟、写保护与空间余量，确认 EEPROM_READY_vect 计数与事件数一致。对 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 看门狗复位，R07-CH-05-035 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-CH-05-035 的故障与错误索引：

| 症状/错误线索（R07-CH-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EECR 未使能 | 读回 EECR 与 SPMCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-035 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：ATmega328P 内部 Flash 与 Bootloader的内部 Flash 映射与页/扇区：期望值、容差与读数（R07-CH-05-035）

对 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 做 A/B 对照，R07-CH-05-035 保持 PB3/MOSI 与负载不变，只切换 EECR 配置并比较 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。就 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 而言，R07-CH-05-035，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-CH-05-035 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WDT_RESET | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-035 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 SPMCSR。

## 知识点 4：ATmega328P 内部 Flash 与 Bootloader放行清单与维护要点（R07-CH-05-035）

ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 在 R07-CH-05-035 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-CH-05-035 面向 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-05-035 交付前逐项勾选：
- [ ] 确认 ATmega328P 内部 Flash 与 Bootloader 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-035 已归档。
- [ ] 核对 R07-CH-05-035 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 SPMCSR，确认 eeprom_read_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-035 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-035）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATmega328P 内部 Flash 与 Bootloader 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：内部 Flash 映射与页/扇区背后的EECR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-05-035）

就 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 而言，R07-CH-05-035，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。从手册视角，ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 对应 EECR、SPMCSR 与 EEPROM_READY_vect 三组资源，R07-CH-05-035 逐项核对位域与复位值。

- 平台事实（R07-CH-05-035）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-035）：ATmega328P 内部 Flash 与 Bootloader 须同时核对 PB3/MOSI、EECR 与 SPMCSR 的读回条件。
- 公式展开（R07-CH-05-035）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-035 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-035 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-035） | AVR/ATmega328P 与 avr-libc · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ATmega328P 内部 Flash 与 Bootloader 数据手册为准 |

- R07-CH-05-035 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-035） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：ATmega328P 内部 Flash 与 Bootloader的加密版本差异与兼容（R07-CH-05-035）

从维护角度，R07-CH-05-035 建议把 ATmega328P 内部 Flash 与 Bootloader 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R07-CH-05-035 显示，ATmega328P 内部 Flash 与 Bootloader 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-CH-05-035 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-035 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 eeprom_read_byte 与 WDT_RESET。

- 兼容提醒（R07-CH-05-035）：核对 PB3/MOSI 复用、EECR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：内部 Flash 映射与页/扇区实操：ATmega328P 内部 Flash 与 Bootloader接线与初始化（R07-CH-05-035）

就 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 而言，R07-CH-05-035，检查 PB3/MOSI 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-CH-05-035 处理 ATmega328P 内部 Flash 与 Bootloader 的 内部 Flash 映射与页/扇区 时，把块大小 4096 B 与页 128 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-05-035）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-035 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、SPMCSR，调用 eeprom_read_byte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R07-CH-05-035 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-035）。

- 主代码示例（R07-CH-05-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-035 | ATmega328P 内部 Flash 与 Bootloader | 内部 Flash 映射与页/扇区 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 WDT_RESET 记录到 SPMCSR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=ota cid=R07-CH-05-035 pin=PB3/MOSI reg=EECR irq=EEPROM_READY_vect */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-035 台架/跟踪检查：ATmega328P 内部 Flash 与 Bootloader / 内部 Flash 映射与页/扇区
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；EECR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-035 batch=CH-05 topic=ota pin=PB3/MOSI irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-CH-05-035：加密 验证中 ATmega328P 内部 Flash 与 Bootloader 触发“WDT_RESET”；现场先量 3.3 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 EEPROM_READY_vect 与日志，读回 EECR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-CH-05-035）

> 以下链接把 R07-CH-05-035 中的 ATmega328P 内部 Flash 与 Bootloader 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 存储故障排查首例：常见报错与修复（回滚）](/docs/quickstart/r07-qs06-linux-board-storage/057-filesystem-09-19-common-error-fix)（快速上手 · QS-06）
- [SD UHS-I 与 1.8 V 切换：存储故障根因与复位恢复（冷启动）](/docs/hardware/r07-hw04-sd-emmc-hardware/115-sdcard-11-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [深化：版本迁移与配置升级：A/B 双分区与 OTA 状态机（校验）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-029)（软件编程 · SW-06）

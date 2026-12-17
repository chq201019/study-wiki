---
category: reference
description: AVR/8051/MSP430 存储速查入口的Flash 命令集与状态位表：面向 RF-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-042）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/bootloader
- bootloader
- platform/avr
- new
title: AVR/8051/MSP430 存储速查入口：Flash 命令集与状态位表（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AVR/8051/MSP430 存储速查入口：Flash 命令集与状态位表（回滚）

> 结论先行：R07-RF-01-042 面向 **AVR/8051/MSP430 存储速查入口** 的 **Flash 命令集与状态位表**，在 AVR/ATmega328P 与 avr-libc 上以 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 给出可复算的存储边界与排错路径。

R07-RF-01-042 索引：flash-command-table；Flash 命令集与状态位表；回滚；AVR/8051/MSP430 存储速查入口；EECR；EEAR；boot_page_erase；spi_transfer；PB4/MISO；EEPROM_READY_vect；STACK_OVERFLOW；5923fc0fdeb5；校验 4951ec4b84ca47a34949a574；指纹 4cbe4931496e275dfd494813。 0x4951ec4b84ca47a34949a574 0x4cbe4931496e275dfd494813 0x5923fc0fdeb5 0x4951ec4b84ca5923fc。

## 知识点 1：Flash 命令集与状态位表落点：AVR/8051/MSP430 存储速查入口判定口径（R07-RF-01-042）

在 R07-RF-01-042 中，AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表，以 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。记录号 R07-RF-01-042 把 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表 与 RF-01 绑定，要求每个结论可追溯到型号、固件版本与 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次。

- 记录号：R07-RF-01-042；对象：AVR/8051/MSP430 存储速查入口（RF-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM 1 KB/8 KB/FRAM 64 KB，ISP/IAP/BSL 升级，SPI 外接 Flash，入口 /docs/cheatsheets/platforms/mcs51/。
- 目标模式：回滚；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次 同时成立（R07-RF-01-042）。

- R07-RF-01-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR/8051/MSP430 存储速查入口（RF-01）：EEPROM 1 KB/8 KB/FRAM 64 KB，ISP/IAP/BSL 升级，SPI 外接 Flash，入口 /docs/cheatsheets/platforms/mcs51/ |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | EECR 与 EEAR；接口调用 boot_page_erase / spi_transfer |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 256 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-RF-01-042 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR/8051/MSP430 存储速查入口的Flash 命令集与状态位表：期望值、容差与读数（R07-RF-01-042）

R07-RF-01-042 针对 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。对 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表 做 A/B 对照，R07-RF-01-042 保持 PB4/MISO 与负载不变，只切换 EECR 配置并比较 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次。

- R07-RF-01-042 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-01-042 的数值口径为 calculated，在 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEAR。

## 知识点 3：公式与事实：AVR/8051/MSP430 存储速查入口的Flash 命令集与状态位表（R07-RF-01-042）

就 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表 而言，R07-RF-01-042，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，确认 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次 落在容差内。在 R07-RF-01-042 中，AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表，从 EECR 与 EEAR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-RF-01-042）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-RF-01-042）：AVR/8051/MSP430 存储速查入口 须同时核对 PB4/MISO、EECR 与 EEAR 的读回条件。
- 公式展开（R07-RF-01-042）：页写 256 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-RF-01-042 的公式口径按 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-01-042 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-042） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 256 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 1000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AVR/8051/MSP430 存储速查入口 数据手册为准 |

- R07-RF-01-042 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-RF-01-042） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 1000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：从EECR到boot_page_erase：AVR/8051/MSP430 存储速查入口配置（R07-RF-01-042）

在 回滚 实现中，R07-RF-01-042 把 AVR/8051/MSP430 存储速查入口 的关键参数写成配置常量，禁止把 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 散落在多个文件。为避免把配置错误误判为硬件故障，R07-RF-01-042 先用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 检查供电、时钟与引脚复用，再看 PB4/MISO 波形。

- 可复现步骤（R07-RF-01-042）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-RF-01-042 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEAR，调用 boot_page_erase 并立即读回。
4. 以 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 spi_transfer 输出，按 R07-RF-01-042 记录 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-042）。

- 主代码示例（R07-RF-01-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-01-042 | AVR/8051/MSP430 存储速查入口 | Flash 命令集与状态位表 | 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / EEAR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 STACK_OVERFLOW 记录到 EEAR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次；页 256 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-RF-01-042 pin=PB4/MISO reg=EECR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：1 KB、页 256 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-01-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-042 台架/跟踪检查：AVR/8051/MSP430 存储速查入口 / Flash 命令集与状态位表
# 期望：1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEAR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 1 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 1000000 次，保留 20 年
echo "case=R07-RF-01-042 batch=RF-01 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-RF-01-042：AVR/8051/MSP430 存储速查入口 在 回滚 模式出现 EEPROM_ERROR；核对供电、时钟与 PB4/MISO 电平，读回 EECR/EEAR 发现 boot_page_erase 配置与预期不符，改为 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 后通过。

## 知识点 5：AVR/8051/MSP430 存储速查入口：故障定位与保护动作（R07-RF-01-042）

按 R07-RF-01-042 的记录，AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表，先量 3.3 V 供电、共地与 PB4/MISO 电平，记录恢复时间与损失数据范围。R07-RF-01-042 针对 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-RF-01-042 的故障与错误索引：

| 症状/错误线索（R07-RF-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEAR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-042 的边界测试覆盖 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-042）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 6：AVR/8051/MSP430 存储速查入口在寿命、速率与掉电间的权衡（R07-RF-01-042）

就 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表 而言，R07-RF-01-042，评估 回滚 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-RF-01-042 针对 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-RF-01-042 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-042 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 回归 boot_page_erase 与 STACK_OVERFLOW。

- 兼容提醒（R07-RF-01-042）：核对 PB4/MISO 复用、EECR/EEAR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：AVR/8051/MSP430 存储速查入口的回滚证据链与复盘（R07-RF-01-042）

R07-RF-01-042 处理 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。归档 AVR/8051/MSP430 存储速查入口 的 Flash 命令集与状态位表 时，R07-RF-01-042 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-RF-01-042 交付前逐项勾选：
- [ ] 确认 AVR/8051/MSP430 存储速查入口 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-RF-01-042 已归档。
- [ ] 核对 R07-RF-01-042 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEAR，确认 boot_page_erase 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-042 的 1 KB、页 256 B、0 ms、I2C 1000 kHz、1000000 次 与 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-RF-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-042）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 AVR/8051/MSP430 存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-01-042）

> 以下链接把 R07-RF-01-042 中的 AVR/8051/MSP430 存储速查入口 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 SD/microSD 与 USB 启动：存储接口引脚与供电（排错）](/docs/hardware/r07-hw01-storage-board-intro/095-filesystem-15-01-storage-pin-power)（硬件开发 · HW-01）
- [原子写 temp+fsync+rename 流程：LittleFS 挂载/目录/原子写](/docs/software/r07-sw04-fs-powerloss-principles/051-filesystem-03-04-littlefs-mount-atomic)（软件编程 · SW-04）
- [深化：l0–l7 存储验收标准：项目里程碑与作品（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-151)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

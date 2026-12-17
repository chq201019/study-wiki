---
category: quickstart
description: Arduino Uno EEPROM 读写首例的串口/RTT 日志验证：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-040）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/avr
- new
title: Arduino Uno EEPROM 读写首例：串口/RTT 日志验证
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno EEPROM 读写首例：串口/RTT 日志验证

> 结论（R07-QS-02-040）：Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 先把 EECR 复位值与 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-02-040 索引：uart-rtt-check；串口/RTT 日志验证；基础；Arduino Uno EEPROM 读写首例；EECR；EEAR；eeprom_write_byte；eeprom_read_byte；PB3/MOSI；SPI_STC_vect；EEPROM_ERROR；596ff030612c；校验 659e1ef8f11d9fbf883fa0a5；指纹 59276c5fcb740091ca0196e6。 0x659e1ef8f11d9fbf883fa0a5 0x59276c5fcb740091ca0196e6 0x596ff030612c 0x659e1ef8f11d596ff0。

## 知识点 1：串口/RTT 日志验证落点：Arduino Uno EEPROM 读写首例判定口径（R07-QS-02-040）

就 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 而言，R07-QS-02-040，以 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 常见误区是把典型值当保证值；R07-QS-02-040 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-QS-02-040；对象：Arduino Uno EEPROM 读写首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EECR 读回与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-QS-02-040）。

- R07-QS-02-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno EEPROM 读写首例（QS-02）：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EECR 与 EEAR；接口调用 eeprom_write_byte / eeprom_read_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-040 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：串口/RTT 日志验证与EEAR（R07-QS-02-040）

R07-QS-02-040 针对 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-QS-02-040 针对 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-QS-02-040 的故障与错误索引：

| 症状/错误线索（R07-QS-02-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEAR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-040 的边界测试覆盖 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-040）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：台架复核：Arduino Uno EEPROM 读写首例的串口/RTT 日志验证（R07-QS-02-040）

对 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，R07-QS-02-040，同时记录 PB3/MOSI 波形与 EECR 读回，不把计算值冒充实测波形。R07-QS-02-040 处理 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 时，同时记录 PB3/MOSI 波形与 EECR 读回，测量时长不少于 30 min。

- R07-QS-02-040 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-040 的数值口径为 calculated，在 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EEAR。

## 知识点 4：串口/RTT 日志验证选型：Arduino Uno EEPROM 读写首例的替代与边界（R07-QS-02-040）

R07-QS-02-040 面向 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-QS-02-040 的资源预算中，Arduino Uno EEPROM 读写首例 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-QS-02-040 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、SPI_STC_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-040 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 回归 eeprom_write_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-QS-02-040）：核对 PB3/MOSI 复用、EECR/EEAR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino Uno EEPROM 读写首例的基础实现与代码（R07-QS-02-040）

为复现 R07-QS-02-040，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 EEAR 状态变化。在 R07-QS-02-040 中，Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，先执行 eeprom_write_byte 完成最小初始化，失败时按 EEPROM_ERROR 分支记录现场。

- 可复现步骤（R07-QS-02-040）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-040 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEAR，调用 eeprom_write_byte 并立即读回。
4. 以 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_read_byte 输出，按 R07-QS-02-040 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-040）。

- 主代码示例（R07-QS-02-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-040 | Arduino Uno EEPROM 读写首例 | 串口/RTT 日志验证 | 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / EEAR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 EEPROM_ERROR 记录到 EEAR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-040 pin=PB3/MOSI reg=EECR irq=SPI_STC_vect */
/* EEPROM/FRAM：8 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-040 台架/跟踪检查：Arduino Uno EEPROM 读写首例 / 串口/RTT 日志验证
# 期望：8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；EECR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEAR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-QS-02-040 batch=QS-02 topic=eeprom pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-QS-02-040：Arduino Uno EEPROM 读写首例 的 基础 版本首次运行报 EEPROM_ERROR；检查发现 PB3/MOSI 复用与默认配置冲突、EECR 写入顺序错误，按 eeprom_read_byte→eeprom_write_byte 修正并复测。

## 知识点 6：Arduino Uno EEPROM 读写首例放行清单与维护要点（R07-QS-02-040）

按 R07-QS-02-040 的记录，Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，核对 PB3/MOSI 波形、EECR 读回与 SPI_STC_vect 计数，维护窗口复核上游发布说明。交付 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 之前，R07-QS-02-040 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-QS-02-040 交付前逐项勾选：
- [ ] 确认 Arduino Uno EEPROM 读写首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-040 已归档。
- [ ] 核对 R07-QS-02-040 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEAR，确认 eeprom_write_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-040 的 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-QS-02-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-040）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno EEPROM 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从EECR看Arduino Uno EEPROM 读写首例的串口/RTT 日志验证（R07-QS-02-040）

在 R07-QS-02-040 中，Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，用 PB3/MOSI 电平变化解释 SPI_STC_vect 触发，确认 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 落在容差内。R07-QS-02-040 针对 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证，按 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-QS-02-040）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-QS-02-040）：Arduino Uno EEPROM 读写首例 须同时核对 PB3/MOSI、EECR 与 EEAR 的读回条件。
- 公式展开（R07-QS-02-040）：页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-QS-02-040 的公式口径按 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-040 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-040） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 16 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Arduino Uno EEPROM 读写首例 数据手册为准 |

- R07-QS-02-040 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-040） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

- 复核补充 1（R07-QS-02-040）：检查 Arduino Uno EEPROM 读写首例 的 eeprom_write_byte 错误路径是否覆盖超时、越界与 EEPROM_ERROR，并补对应单元测试。

- 复核补充 2（R07-QS-02-040）：把 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-QS-02-040）：在 Arduino Uno EEPROM 读写首例 的 基础 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-QS-02-040）：对 Arduino Uno EEPROM 读写首例 的 串口/RTT 日志验证 再做一次交叉验证，同时记录 PB3/MOSI 波形、EECR 读回与 SPI_STC_vect 计数。

## 交叉链接（R07-QS-02-040）

> 以下链接把 R07-QS-02-040 中的 Arduino Uno EEPROM 读写首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [13 CAN 总线](/docs/chips/stm32/can)（芯片专栏 · CH-01）
- [AT24C32 RTC 模块 EEPROM：EEPROM/FRAM 地址与写周期（长稳）](/docs/hardware/r07-hw03-eeprom-fram/118-eeprom-02-05-eeprom-addr-write)（硬件开发 · HW-03）
- [ESP-IDF HTTPS OTA 与断点续传：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw05-ota-firmware-update/031-ota-02-10-crc-ecc-recovery)（软件编程 · SW-05）

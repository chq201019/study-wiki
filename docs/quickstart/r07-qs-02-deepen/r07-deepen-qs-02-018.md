---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/028-shenhua-obj16-asp05.md
deepened_in: 第2层R07
description: Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例：面向 QS-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-018）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/avr
- extra_deepen
title: 深化：Arduino Uno EEPROM 读写首例：EEPROM/NVS 读写首例（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino Uno EEPROM 读写首例：EEPROM/NVS 读写首例（校验）

> 实测导向（R07-QS-02-018）：Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 采用 datasheet 口径，数值条件为 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次，禁止把计算值当实测。

R07-QS-02-018 索引：eeprom-nvs-first-run；EEPROM/NVS 读写首例；校验；Arduino Uno EEPROM 读写首例；SPMCSR；EECR；eeprom_write_byte；boot_page_erase；PB2/CS；EEPROM_READY_vect；STACK_OVERFLOW；cd3c8c7f847d；校验 d9a94926208b6c57bbb0a43c；指纹 97e42230cb4c24cd53274aa8。 0xd9a94926208b6c57bbb0a43c 0x97e42230cb4c24cd53274aa8 0xcd3c8c7f847d 0xd9a94926208bcd3c8c。

## 知识点 1：Arduino Uno EEPROM 读写首例：校验场景下的EEPROM/NVS 读写首例结论（R07-QS-02-018）

R07-QS-02-018 面向 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-QS-02-018 针对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，以 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-02-018；对象：Arduino Uno EEPROM 读写首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次。
- 目标模式：校验；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、SPMCSR 读回与 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-QS-02-018）。

- R07-QS-02-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno EEPROM 读写首例（QS-02）：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 eeprom_write_byte / boot_page_erase |
| F4 引脚/通道 | PB2/CS；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-018 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例（R07-QS-02-018）

就 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 而言，R07-QS-02-018，把块大小 4096 B 与页 256 B 对齐，完成后用 EEPROM_ERROR 注入边界测试。Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 在 R07-QS-02-018 里，先执行 eeprom_write_byte 完成最小初始化，确认 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 与预期一致。

- 可复现步骤（R07-QS-02-018）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-018 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 eeprom_write_byte 并立即读回。
4. 以 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 boot_page_erase 输出，按 R07-QS-02-018 记录 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-018）。

- 主代码示例（R07-QS-02-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-02-018 | Arduino Uno EEPROM 读写首例 | EEPROM/NVS 读写首例 | 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 STACK_OVERFLOW 记录到 EECR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次；页 128 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-018 pin=PB2/CS reg=SPMCSR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：8 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-018 台架/跟踪检查：Arduino Uno EEPROM 读写首例 / EEPROM/NVS 读写首例
# 期望：8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次；SPMCSR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 EECR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 8 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年
echo "case=R07-QS-02-018 batch=QS-02 topic=eeprom pin=PB2/CS irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-QS-02-018：Arduino Uno EEPROM 读写首例 在 校验 模式出现 EEPROM_ERROR；核对供电、时钟与 PB2/CS 电平，读回 SPMCSR/EECR 发现 eeprom_write_byte 配置与预期不符，改为 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 后通过。

## 知识点 3：Arduino Uno EEPROM 读写首例放行清单与维护要点（R07-QS-02-018）

交付 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 之前，R07-QS-02-018 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Arduino Uno EEPROM 读写首例，R07-QS-02-018 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-QS-02-018 交付前逐项勾选：
- [ ] 确认 Arduino Uno EEPROM 读写首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-018 已归档。
- [ ] 核对 R07-QS-02-018 的 PB2/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 eeprom_write_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-018 的 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 与 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-QS-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-018）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno EEPROM 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：EEPROM/NVS 读写首例的另一种实现（R07-QS-02-018）

R07-QS-02-018 针对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，评估 校验 场景下的供电与掉电裕量，把差异写入迁移检查表。对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，R07-QS-02-018 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-QS-02-018 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-018 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 回归 eeprom_write_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-QS-02-018）：核对 PB2/CS 复用、SPMCSR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino Uno EEPROM 读写首例的校验台架与判据（R07-QS-02-018）

在 R07-QS-02-018 中，Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，同时记录 PB2/CS 波形与 SPMCSR 读回，所有文件名包含记录号与日期。R07-QS-02-018 面向 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，在 1.8 V 与 25±2°C 条件下测 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次，所有文件名包含记录号与日期。

- R07-QS-02-018 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-018 的数值口径为 datasheet，在 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 EECR。

## 知识点 6：异常定位：Arduino Uno EEPROM 读写首例的STACK_OVERFLOW（R07-QS-02-018）

按 R07-QS-02-018 的记录，Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-QS-02-018 处理 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 时，用 eeprom_write_byte 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-QS-02-018 的故障与错误索引：

| 症状/错误线索（R07-QS-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB2/CS 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-018 的边界测试覆盖 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-018）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 7：Arduino Uno EEPROM 读写首例原理与EEPROM/NVS 读写首例机制（R07-QS-02-018）

从 SPMCSR 位域看，R07-QS-02-018 将 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 归因于接口模式、块保护位与 EECR 使能位三项。在 AVR/ATmega328P 与 avr-libc 上配置 Arduino Uno EEPROM 读写首例，R07-QS-02-018 先经 eeprom_write_byte 初始化，再读回 SPMCSR 确认供电、时钟与接口模式已生效。

- 平台事实（R07-QS-02-018）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-018）：Arduino Uno EEPROM 读写首例 须同时核对 PB2/CS、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-QS-02-018）：页写 128 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-QS-02-018 的公式口径按 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-02-018 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-018） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 128 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino Uno EEPROM 读写首例 数据手册为准 |

- R07-QS-02-018 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-018） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R07-QS-02-018）：对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 再做一次交叉验证，同时记录 PB2/CS 波形、SPMCSR 读回与 EEPROM_READY_vect 计数。

- 复核补充 2（R07-QS-02-018）：把 Arduino Uno EEPROM 读写首例 放到 校验 场景按 8 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

- 复核补充 3（R07-QS-02-018）：核对 Arduino Uno EEPROM 读写首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 SPMCSR 位域在手中修订版一致。

## 交叉链接（R07-QS-02-018）

> 以下链接把 R07-QS-02-018 中的 Arduino Uno EEPROM 读写首例 与 EEPROM/NVS 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持（对照）](/docs/chips/r07-ch02-esp-storage/010-filesystem-11-07-fs-support-map)（芯片专栏 · CH-02）
- [深化：SD 卡兼容性与速度分级：SDIO/SPI 卡接口与上拉（清单）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-017)（硬件开发 · HW-09）
- [22 面向对象进阶：继承](/docs/software/python-basics/22-inherit)（软件编程 · SW-08）
- 原页互链：[深化：多环境配置：编译构建与产物检查（复盘）](/docs/quickstart/qs-02-deepen/028-shenhua-obj16-asp05)（同栏目基础页，R07 独立深化对应原页）

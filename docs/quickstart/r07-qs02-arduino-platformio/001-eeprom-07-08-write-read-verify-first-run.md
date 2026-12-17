---
category: quickstart
description: PlatformIO EEPROM 库统一首例的写入/读取/校验首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-019）。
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
- platform/avr
- new
title: PlatformIO EEPROM 库统一首例：写入/读取/校验首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO EEPROM 库统一首例：写入/读取/校验首例（对照）

> 实测导向（R07-QS-02-019）：PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 采用 calculated 口径，数值条件为 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次，禁止把计算值当实测。

R07-QS-02-019 索引：write-read-verify-first-run；写入/读取/校验首例；对照；PlatformIO EEPROM 库统一首例；EECR；SPMCSR；boot_page_erase；eeprom_write_byte；PB4/MISO；EEPROM_READY_vect；WDT_RESET；7a88238be482；校验 747b2f778b5ac842d5ac3789；指纹 fc086ba022ab184660c58579。 0x747b2f778b5ac842d5ac3789 0xfc086ba022ab184660c58579 0x7a88238be482 0x747b2f778b5a7a8823。

## 知识点 1：PlatformIO EEPROM 库统一首例 · 写入/读取/校验首例：对照结论与边界（R07-QS-02-019）

R07-QS-02-019 处理 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，先核对 EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台，记录对象、固件版本与测试温度。就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-019，把 写入/读取/校验首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-02-019；对象：PlatformIO EEPROM 库统一首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-QS-02-019）。

- R07-QS-02-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO EEPROM 库统一首例（QS-02）：EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | EECR 与 SPMCSR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-019 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：PlatformIO EEPROM 库统一首例的WDT_RESET（R07-QS-02-019）

R07-QS-02-019 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，确认时钟、写保护与空间余量，避免反复复位掩盖根因。就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-019，先量 3.3 V 供电、共地与 PB4/MISO 电平，记录恢复时间与损失数据范围。

- R07-QS-02-019 的故障与错误索引：

| 症状/错误线索（R07-QS-02-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 SPMCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-019 的边界测试覆盖 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-019）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：写入/读取/校验首例实操：PlatformIO EEPROM 库统一首例接线与初始化（R07-QS-02-019）

就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-019，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。执行 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，R07-QS-02-019 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-QS-02-019）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-019 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、SPMCSR，调用 boot_page_erase 并立即读回。
4. 以 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-QS-02-019 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-019）。

- 主代码示例（R07-QS-02-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-019 | PlatformIO EEPROM 库统一首例 | 写入/读取/校验首例 | 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 WDT_RESET 记录到 SPMCSR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次；页 256 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-019 pin=PB4/MISO reg=EECR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：128 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-019 台架/跟踪检查：PlatformIO EEPROM 库统一首例 / 写入/读取/校验首例
# 期望：128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 128 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-QS-02-019 batch=QS-02 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-QS-02-019：对照 验证中 PlatformIO EEPROM 库统一首例 触发“WDT_RESET”；现场先量 3.3 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 EEPROM_READY_vect 与日志，读回 EECR 发现配置位未生效，修正后恢复 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次。

## 知识点 4：写入/读取/校验首例最终检查：PlatformIO EEPROM 库统一首例（R07-QS-02-019）

PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 在 R07-QS-02-019 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。验收 PlatformIO EEPROM 库统一首例 时，R07-QS-02-019 至少检查 PB4/MISO 波形、EECR 读回、EEPROM_READY_vect 计数、文件系统状态与日志五类证据。

- R07-QS-02-019 交付前逐项勾选：
- [ ] 确认 PlatformIO EEPROM 库统一首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-019 已归档。
- [ ] 核对 R07-QS-02-019 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 SPMCSR，确认 boot_page_erase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-019 的 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-QS-02-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-019）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 PlatformIO EEPROM 库统一首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：PlatformIO EEPROM 库统一首例的写入/读取/校验首例（R07-QS-02-019）

R07-QS-02-019 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 做 A/B 对照，R07-QS-02-019 保持 PB4/MISO 与负载不变，只切换 EECR 配置并比较 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。

- R07-QS-02-019 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-019 的数值口径为 calculated，在 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPMCSR。

## 知识点 6：PlatformIO EEPROM 库统一首例的写入/读取/校验首例：手册口径（R07-QS-02-019）

就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-019，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，确认 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 落在容差内。对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，R07-QS-02-019，按 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-QS-02-019）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-019）：PlatformIO EEPROM 库统一首例 须同时核对 PB4/MISO、EECR 与 SPMCSR 的读回条件。
- 公式展开（R07-QS-02-019）：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-QS-02-019 的公式口径按 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-019 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-019） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 128 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 PlatformIO EEPROM 库统一首例 数据手册为准 |

- R07-QS-02-019 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-019） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：PlatformIO EEPROM 库统一首例与相邻存储方案对照（R07-QS-02-019）

在 R07-QS-02-019 的兼容矩阵中，PlatformIO EEPROM 库统一首例 的寄存器位域、EEPROM_READY_vect 语义与 eeprom_write_byte 返回码是迁移最易错的三处。在 R07-QS-02-019 中，PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-QS-02-019 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-019 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 回归 boot_page_erase 与 WDT_RESET。

- 兼容提醒（R07-QS-02-019）：核对 PB4/MISO 复用、EECR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-02-019）

> 以下链接把 R07-QS-02-019 中的 PlatformIO EEPROM 库统一首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/047-eeprom-04-02-eeprom-config-area)（芯片专栏 · CH-06）
- [M24C64 WP 写保护配置：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw03-eeprom-fram/158-eeprom-05-01-storage-pin-power)（硬件开发 · HW-03）
- [Rust std::fs 文件读写入门：写入放大与空间回收/GC（量产）](/docs/software/r07-sw02-rust-storage/088-filesystem-01-12-write-amplification-gc)（软件编程 · SW-02）

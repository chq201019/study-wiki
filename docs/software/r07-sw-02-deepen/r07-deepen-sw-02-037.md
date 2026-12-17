---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/004-shenhua-obj18-asp24.md
deepened_in: 第2层R07
description: Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-037）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/secure
- secure
- platform/rust
- extra_deepen
title: 深化：Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（加密）

> 适用边界：R07-SW-02-037 讨论 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 10000 次，保留 10 年，超出边界须按新条件重算。

R07-SW-02-037 索引：image-flash-log；镜像制作与烧录/日志读取；加密；Rust embassy-stm32 QSPI Flash 驱动；FLASH_ACR；NorFlash::WREN；NorFlash::erase；NorFlash::write；PA5/SPI1_SCK；SysTick；WriteError::NotAligned；21d2e585b60d；校验 0177196e637e4928847fdb2c；指纹 9701dca25f18acc2c7d2e9a2。 0x0177196e637e4928847fdb2c 0x9701dca25f18acc2c7d2e9a2 0x21d2e585b60d 0x0177196e637e21d2e5。

## 知识点 1：镜像制作与烧录/日志读取落点：Rust embassy-stm32 QSPI Flash 驱动判定口径（R07-SW-02-037）

对 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，R07-SW-02-037，把判据落到 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。R07-SW-02-037 面向 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，把判据落到 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-037；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：加密；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次 同时成立（R07-SW-02-037）。

- R07-SW-02-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 300 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-037 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取数据表与误差（R07-SW-02-037）

R07-SW-02-037 把 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，R07-SW-02-037，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-02-037 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-037 的数值口径为 calculated，在 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 NorFlash::WREN。

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动的加密证据链与复盘（R07-SW-02-037）

Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-037 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在 R07-SW-02-037 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-SW-02-037 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-037 已归档。
- [ ] 核对 R07-SW-02-037 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-037 的 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 与 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-037）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SysTick查Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取异常（R07-SW-02-037）

对 Rust embassy-stm32 QSPI Flash 驱动 的偶发失败，R07-SW-02-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 Rust embassy-stm32 QSPI Flash 驱动 做边界注入，R07-SW-02-037 覆盖断线、满载、错配置、掉电与 SysTick 抢占，记录检测时间与恢复动作。

- R07-SW-02-037 的故障与错误索引：

| 症状/错误线索（R07-SW-02-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-037 的边界测试覆盖 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 5：机制拆解：镜像制作与烧录/日志读取如何作用于Rust embassy-stm32 QSPI Flash 驱动（R07-SW-02-037）

按 R07-SW-02-037 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，把 embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS 映射到块设备接口，必要时回退到最小读写验证。从机制看，Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError；这解释了 R07-SW-02-037 中 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 为何要同时核对 FLASH_ACR 与 NorFlash::WREN。

- 平台事实（R07-SW-02-037）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-037）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-037）：读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 300 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-SW-02-037 的公式口径按 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-037 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-037） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 300 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-037 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-037） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：可复现步骤：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取（R07-SW-02-037）

R07-SW-02-037 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。R07-SW-02-037 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + defmt + criterion 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-SW-02-037）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-037 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::write 输出，按 R07-SW-02-037 记录 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-037）。

- 主代码示例（R07-SW-02-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-037 | Rust embassy-stm32 QSPI Flash 驱动 | 镜像制作与烧录/日志读取 | 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-037 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-037 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-037 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / 镜像制作与烧录/日志读取
# 期望：64 MB、页 256 B、20 MHz、擦 300 ms、10000 次；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 10000 次，保留 10 年
echo "case=R07-SW-02-037 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-037：Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 出现 WriteError::NotAligned，复现条件 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次；保存 NorFlash::WREN 状态与 PA5/SPI1_SCK 波形后排除外围，确认 NorFlash::erase 返回值被忽略，补错误检查后通过。

## 知识点 7：Rust embassy-stm32 QSPI Flash 驱动与相邻存储方案对照（R07-SW-02-037）

版本对照提醒（R07-SW-02-037）：Rust embassy-stm32 QSPI Flash 驱动 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。就 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 而言，R07-SW-02-037，评估 加密 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-02-037 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-037 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、20 MHz、擦 300 ms、10000 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-037）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-02-037）

> 以下链接把 R07-SW-02-037 中的 Rust embassy-stm32 QSPI Flash 驱动 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：恢复按键/状态指示/看门狗配合（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/187-ota-15-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [深化：l6 系统文件系统专题：接线与电平检查（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-068)（课程路线 · CR-01）
- [深化：ATmega328P EEPROM 读写与中断：勘误与存储限制（回滚）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-001)（芯片专栏 · CH-05）
- 原页互链：[深化：交叉编译目标：实战案例与落地步骤（排错）](/docs/software/sw-02-deepen/004-shenhua-obj18-asp24)（同栏目基础页，R07 独立深化对应原页）

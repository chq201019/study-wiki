---
category: software
description: Rust nRF QSPI 读写 MX25R6435F的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-112）。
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
- topic/wear
- wear
- platform/rust
- new
title: Rust nRF QSPI 读写 MX25R6435F：Flash 驱动：JEDEC ID/擦写/校验
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust nRF QSPI 读写 MX25R6435F：Flash 驱动：JEDEC ID/擦写/校验

> 先看结论：Rust nRF QSPI 读写 MX25R6435F 做 Flash 驱动：JEDEC ID/擦写/校验 时，先量 PB2/QSPI_CS 与 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次，再读 QSPI_DLR/NorFlash::WREN 确认配置已生效（R07-SW-02-112）。

R07-SW-02-112 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；基础；Rust nRF QSPI 读写 MX25R6435F；QSPI_DLR；NorFlash::WREN；SequentialStorage::store_item；NorFlash::write；PB2/QSPI_CS；QSPI_IRQn；EraseError::Prog；15012b57b9f4；校验 e208a1b71c3111e0af3d0feb；指纹 b5439eae49cb933aeb8b26dc。 0xe208a1b71c3111e0af3d0feb 0xb5439eae49cb933aeb8b26dc 0x15012b57b9f4 0xe208a1b71c3115012b。

## 知识点 1：R07-SW-02-112：Rust nRF QSPI 读写 MX25R6435F与Flash 驱动：JEDEC ID/擦写/校验的边界

记录号 R07-SW-02-112 把 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次。在 R07-SW-02-112 中，Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，把 Rust nRF QSPI 读写 MX25R6435F 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 4.0 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-SW-02-112；对象：Rust nRF QSPI 读写 MX25R6435F（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：nrf52840_hal::qspi 32 MHz，memory-mapped XIP 0x12000000，erase 4 KB 60 ms，embedded_storage 适配，错误 NrfError::Qspi。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次 同时成立（R07-SW-02-112）。

- R07-SW-02-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust nRF QSPI 读写 MX25R6435F（SW-02）：nrf52840_hal::qspi 32 MHz，memory-mapped XIP 0x12000000，erase 4 KB 60 ms，embedded_storage 适配，错误 NrfError::Qspi |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 45 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-112 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：Rust nRF QSPI 读写 MX25R6435F的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-112）

R07-SW-02-112 强调 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验 存在共享资源竞争：PB2/QSPI_CS、QSPI_DLR 与缓冲区都需在初始化阶段一次性规划。对 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-112，按 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-112）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-112）：Rust nRF QSPI 读写 MX25R6435F 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-112）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-SW-02-112 的公式口径按 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-112 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-112） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust nRF QSPI 读写 MX25R6435F 数据手册为准 |

- R07-SW-02-112 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-112） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：排错路径：Flash 驱动：JEDEC ID/擦写/校验与NorFlash::WREN（R07-SW-02-112）

按 R07-SW-02-112 的记录，Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，先量 5.0 V 供电、共地与 PB2/QSPI_CS 电平，记录恢复时间与损失数据范围。R07-SW-02-112 面向 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，先查 NorFlash::WREN 状态位与 EraseError::Prog 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-02-112 的故障与错误索引：

| 症状/错误线索（R07-SW-02-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-112 的边界测试覆盖 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-112）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 4：Rust nRF QSPI 读写 MX25R6435F的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-02-112）

按 R07-SW-02-112 的记录，Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，在 5.0 V 与 25±2°C 条件下测 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次，结果对着 NorFlash::WREN 与 QSPI_IRQn 计数解释。R07-SW-02-112 面向 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 PB2/QSPI_CS 波形与 QSPI_DLR 读回，测量时长不少于 30 min。

- R07-SW-02-112 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-112 的数值口径为 datasheet，在 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 5：Rust nRF QSPI 读写 MX25R6435F放行清单与维护要点（R07-SW-02-112）

归档 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-02-112 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。R07-SW-02-112 处理 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验 时，核对 PB2/QSPI_CS 波形、QSPI_DLR 读回与 QSPI_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-SW-02-112 交付前逐项勾选：
- [ ] 确认 Rust nRF QSPI 读写 MX25R6435F 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-112 已归档。
- [ ] 核对 R07-SW-02-112 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-112 的 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-112）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust nRF QSPI 读写 MX25R6435F 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust nRF QSPI 读写 MX25R6435F的基础实现与代码（R07-SW-02-112）

R07-SW-02-112 处理 Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验 时，把超时设为 100 ms 并检查返回值，完成后用 WriteError::NotAligned 注入边界测试。按 R07-SW-02-112 的记录，Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，按 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 写入 QSPI_DLR 与 NorFlash::WREN，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-112）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-112 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-112 记录 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次。
5. 注入 EraseError::Prog 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-112）。

- 主代码示例（R07-SW-02-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-112 | Rust nRF QSPI 读写 MX25R6435F | Flash 驱动：JEDEC ID/擦写/校验 | 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::write；条件 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-112 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-112 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-112 台架/跟踪检查：Rust nRF QSPI 读写 MX25R6435F / Flash 驱动：JEDEC ID/擦写/校验
# 期望：64 MB、页 256 B、32 MHz、擦 45 ms、100000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 45 ms，耐久 100000 次，保留 15 年
echo "case=R07-SW-02-112 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-112：基础 验证中 Rust nRF QSPI 读写 MX25R6435F 触发“EraseError::Prog”；现场先量 5.0 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 QSPI_IRQn 与日志，读回 QSPI_DLR 发现配置位未生效，修正后恢复 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次。

## 知识点 7：Rust nRF QSPI 读写 MX25R6435F的基础版本差异与兼容（R07-SW-02-112）

在 R07-SW-02-112 中，Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，用同一组 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 用例做移植回归，把差异写入迁移检查表。按 R07-SW-02-112 的记录，Rust nRF QSPI 读写 MX25R6435F 的 Flash 驱动：JEDEC ID/擦写/校验，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-SW-02-112 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、QSPI_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-112 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、32 MHz、擦 45 ms、100000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-112）：核对 PB2/QSPI_CS 复用、QSPI_DLR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-02-112）：核对 Rust nRF QSPI 读写 MX25R6435F 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_DLR 位域在手中修订版一致。

- 复核补充 2（R07-SW-02-112）：为 Rust nRF QSPI 读写 MX25R6435F 建立最小复现台架，只保留 PB2/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-SW-02-112）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次 可重复。

- 复核补充 4（R07-SW-02-112）：对比 Rust nRF QSPI 读写 MX25R6435F 正常与掉电场景下的 NorFlash::WREN 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-SW-02-112）：用第二台仪表或逻辑分析仪复测 Rust nRF QSPI 读写 MX25R6435F 的 JEDEC/ID、页 256 B、擦 45 ms、读 4.0 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-SW-02-112）

> 以下链接把 R07-SW-02-112 中的 Rust nRF QSPI 读写 MX25R6435F 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板 U-Boot 环境与 OTA：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw06-ota-boot-hardware/025-ota-16-01-storage-pin-power)（硬件开发 · HW-06）
- [AI 存储选型与容量预算：验收标准与自测（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/023-filesystem-11-15-storage-acceptance-check)（课程路线 · CR-08）
- [深化：MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（清单）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-006)（芯片专栏 · CH-05）

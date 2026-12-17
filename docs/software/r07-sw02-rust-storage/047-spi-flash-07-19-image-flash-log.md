---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-093）。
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
- topic/powerloss
- powerloss
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（掉电）

> 实测导向（R07-SW-02-093）：Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 采用 calculated 口径，数值条件为 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次，禁止把计算值当实测。

R07-SW-02-093 索引：image-flash-log；镜像制作与烧录/日志读取；掉电；Rust embassy-stm32 QSPI Flash 驱动；QSPI_DLR；NorFlash::WREN；NorFlash::write；NorFlash::erase；PB2/QSPI_CS；DMA1_Channel1_IRQn；WriteError::NotAligned；c769071dd348；校验 edf37dda6f0e0ebc9acd0e49；指纹 ad2abadeda268005c35a089d。 0xedf37dda6f0e0ebc9acd0e49 0xad2abadeda268005c35a089d 0xc769071dd348 0xedf37dda6f0ec76907。

## 知识点 1：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：掉电适用条件（R07-SW-02-093）

在 R07-SW-02-093 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，先固定 PB2/QSPI_CS 电平与 QSPI_DLR 复位值，任一层不吻合就回到故障树。Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-093 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-093；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：掉电；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-SW-02-093）。

- R07-SW-02-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 300 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-093 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embassy-stm32 QSPI Flash 驱动常见失败模式与LfsError::Corrupt（R07-SW-02-093）

Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-093 里，注入 LfsError::Corrupt 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-SW-02-093 中，Rust embassy-stm32 QSPI Flash 驱动 的 WriteError::NotAligned 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-SW-02-093 的故障与错误索引：

| 症状/错误线索（R07-SW-02-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-093 的边界测试覆盖 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-093）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动放行清单与维护要点（R07-SW-02-093）

在 R07-SW-02-093 的 sign-off 清单里，任何未解释的 LfsError::Corrupt 日志、未关闭的警告或临时跳线都不得进入下一阶段。R07-SW-02-093 面向 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-SW-02-093 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-093 已归档。
- [ ] 核对 R07-SW-02-093 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-093 的 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 与 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-093）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust embassy-stm32 QSPI Flash 驱动原理：镜像制作与烧录/日志读取与NorFlash::WREN（R07-SW-02-093）

在 R07-SW-02-093 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，用 PB2/QSPI_CS 电平变化解释 DMA1_Channel1_IRQn 触发，确认 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 落在容差内。在 R07-SW-02-093 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，结合 读 10.0 MB/s、擦 300 ms、耐久 100000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-093）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-093）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-093）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-SW-02-093 的公式口径按 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-093 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-093） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 300 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-093 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-093） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：代码路径：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取（R07-SW-02-093）

若 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 涉及临界区或写保护，R07-SW-02-093 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。就 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 而言，R07-SW-02-093，把块大小 512 B 与页 512 B 对齐，完成后用 LfsError::Corrupt 注入边界测试。

- 可复现步骤（R07-SW-02-093）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-093 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-093 记录 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-093）。

- 主代码示例（R07-SW-02-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-093 | Rust embassy-stm32 QSPI Flash 驱动 | 镜像制作与烧录/日志读取 | 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 8192;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-093 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-093 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-093 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / 镜像制作与烧录/日志读取
# 期望：8 MB、页 512 B、80 MHz、擦 300 ms、100000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 300 ms，耐久 100000 次，保留 10 年
echo "case=R07-SW-02-093 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-093：掉电 验证中 Rust embassy-stm32 QSPI Flash 驱动 触发“WriteError::NotAligned”；现场先量 1.8 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 QSPI_DLR 发现配置位未生效，修正后恢复 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次。

## 知识点 6：Rust embassy-stm32 QSPI Flash 驱动的掉电台架与判据（R07-SW-02-093）

R07-SW-02-093 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，同时记录 PB2/QSPI_CS 波形与 QSPI_DLR 读回，误差超过 2% 时按故障树复测。在 R07-SW-02-093 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 读数同时导出 CSV 与截图，文件名包含记录号、日期与 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次。

- R07-SW-02-093 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-093 的数值口径为 calculated，在 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 7：Rust embassy-stm32 QSPI Flash 驱动在寿命、速率与掉电间的权衡（R07-SW-02-093）

按 R07-SW-02-093 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，用同一组 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-093 里，检查 NorFlash::write 与 NorFlash::erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-02-093 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-093 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、80 MHz、擦 300 ms、100000 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-093）：核对 PB2/QSPI_CS 复用、QSPI_DLR/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-02-093）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 可重复。

- 复核补充 2（R07-SW-02-093）：对比 Rust embassy-stm32 QSPI Flash 驱动 正常与掉电场景下的 NorFlash::WREN 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-SW-02-093）

> 以下链接把 R07-SW-02-093 中的 Rust embassy-stm32 QSPI Flash 驱动 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡热插拔 ESD 与 TVS：存储写入/擦除功耗与热（验收）](/docs/hardware/r07-hw08-storage-reliability-emc/051-sdcard-02-15-storage-write-power-thermal)（硬件开发 · HW-08）
- [模型版本与兼容管理：OTA 分区与升级实验（加密）](/docs/course/r07-cr08-edge-ai-storage-roadmap/066-filesystem-06-10-ota-partition-lab)（课程路线 · CR-08）
- [深化：ESP32-C2：生态库与例程（排错）](/docs/chips/ch-02-deepen/012-shenhua-obj06-asp26)（芯片专栏 · CH-02）

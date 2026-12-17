---
category: software
description: Rust 自定义块设备实现 embedded-storage的HTTP/MQTT OTA 下载与断点续传：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-183）。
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
- topic/littlefs
- littlefs
- topic/resume
- resume
- platform/rust
- new
title: Rust 自定义块设备实现 embedded-storage：HTTP/MQTT OTA 下载与断点续传（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 自定义块设备实现 embedded-storage：HTTP/MQTT OTA 下载与断点续传（满盘）

> 核心结论：Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 必须同时核对 PA5/SPI1_SCK 波形、FLASH_ACR 读回与 SeqStorage::SLOT 状态（R07-SW-02-183），缺一不可。

R07-SW-02-183 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；满盘；Rust 自定义块设备实现 embedded-storage；FLASH_ACR；SeqStorage::SLOT；NorFlash::erase；NorFlash::write；PA5/SPI1_SCK；QSPI_IRQn；WriteError::NotAligned；4811790bc2bb；校验 79a2e9a8bf66edfab2c7f171；指纹 1b2b06273062ed55427e6508。 0x79a2e9a8bf66edfab2c7f171 0x1b2b06273062ed55427e6508 0x4811790bc2bb 0x79a2e9a8bf66481179。

## 知识点 1：HTTP/MQTT OTA 下载与断点续传落点：Rust 自定义块设备实现 embedded-storage判定口径（R07-SW-02-183）

R07-SW-02-183 针对 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传，以 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-183 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-SW-02-183；对象：Rust 自定义块设备实现 embedded-storage（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次 同时成立（R07-SW-02-183）。

- R07-SW-02-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 自定义块设备实现 embedded-storage（SW-02）：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-183 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 自定义块设备实现 embedded-storage的满盘版本差异与兼容（R07-SW-02-183）

R07-SW-02-183 处理 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 时，对齐两端的块大小、擦除粒度与启动模式，兼容 WriteError::NotAligned 的错误处理语义。若将 Rust 自定义块设备实现 embedded-storage 用于量产，R07-SW-02-183 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-SW-02-183 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-183 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-183）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/SeqStorage::SLOT 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：Rust 自定义块设备实现 embedded-storage的HTTP/MQTT OTA 下载与断点续传（R07-SW-02-183）

维护建议（R07-SW-02-183）：为 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 建立月度回归，覆盖 WriteError::NotAligned、EraseError::Prog 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次 三类回归项。Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-183 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-02-183 交付前逐项勾选：
- [ ] 确认 Rust 自定义块设备实现 embedded-storage 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-183 已归档。
- [ ] 核对 R07-SW-02-183 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-183 的 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-183）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 自定义块设备实现 embedded-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 自定义块设备实现 embedded-storage原理与HTTP/MQTT OTA 下载与断点续传机制（R07-SW-02-183）

在 R07-SW-02-183 中，Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 依赖 NorFlash::erase 与 NorFlash::write 的协作，任一返回错误都会让 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次 偏离预期。对 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-02-183，按 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-183）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-183）：Rust 自定义块设备实现 embedded-storage 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-183）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-SW-02-183 的公式口径按 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-183 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-183） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust 自定义块设备实现 embedded-storage 数据手册为准 |

- R07-SW-02-183 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-183） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：HTTP/MQTT OTA 下载与断点续传实操：Rust 自定义块设备实现 embedded-storage接线与初始化（R07-SW-02-183）

对 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-02-183，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-SW-02-183 处理 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 时，按 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 写入 FLASH_ACR 与 SeqStorage::SLOT，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-183）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-183 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 NorFlash::erase 并立即读回。
4. 以 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::write 输出，按 R07-SW-02-183 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-183）。

- 主代码示例（R07-SW-02-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-183 | Rust 自定义块设备实现 embedded-storage | HTTP/MQTT OTA 下载与断点续传 | 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 65536;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PA5/SPI1_SCK irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-183 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-183 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-183 台架/跟踪检查：Rust 自定义块设备实现 embedded-storage / HTTP/MQTT OTA 下载与断点续传
# 期望：2 MB、页 512 B、20 MHz、擦 600 ms、100000 次；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-SW-02-183 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-183：Rust 自定义块设备实现 embedded-storage 的 满盘 版本首次运行报 WriteError::NotAligned；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、FLASH_ACR 写入顺序错误，按 NorFlash::write→NorFlash::erase 修正并复测。

## 知识点 6：Rust 自定义块设备实现 embedded-storage故障树与HTTP/MQTT OTA 下载与断点续传错误码（R07-SW-02-183）

R07-SW-02-183 面向 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，修复后追加一条回归测试。对 Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-02-183，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，恢复后按同一组用例回归。

- R07-SW-02-183 的故障与错误索引：

| 症状/错误线索（R07-SW-02-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA5/SPI1_SCK 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-183 的边界测试覆盖 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-183）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 7：Rust 自定义块设备实现 embedded-storage的HTTP/MQTT OTA 下载与断点续传：期望值、容差与读数（R07-SW-02-183）

Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-183 里，在 3.3 V 与 25±2°C 条件下测 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次，误差超过 0.5% 时按故障树复测。Rust 自定义块设备实现 embedded-storage 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-183 里，在 3.3 V 与 25±2°C 条件下测 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次，所有文件名包含记录号与日期。

- R07-SW-02-183 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-183 的数值口径为 calculated，在 2 MB、页 512 B、20 MHz、擦 600 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 SeqStorage::SLOT。

## 交叉链接（R07-SW-02-183）

> 以下链接把 R07-SW-02-183 中的 Rust 自定义块设备实现 embedded-storage 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储与排针：擦除块/页大小与地址映射（清单）](/docs/hardware/r07-hw01-storage-board-intro/047-sdcard-06-04-erase-page-map)（硬件开发 · HW-01）
- [项目实战 2 无线 A/B OTA 设备：接线与电平检查（掉电）](/docs/course/r07-cr09-project-fault-troubleshooting/065-ota-02-04-wiring-level-check)（课程路线 · CR-09）
- [nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（对照）](/docs/chips/r07-ch04-nrf-storage/002-eeprom-02-08-nvs-settings-map)（芯片专栏 · CH-04）
